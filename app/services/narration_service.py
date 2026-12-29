"""Narrow application capability boundary for intelligence tools.

This module currently exposes narration operations only. Add other tool-facing
capabilities explicitly when their contracts are known; avoid a generic
getattr/call-method escape hatch.

Tool command parsing and ToolError translation remain in intelligence/tools.
"""

from __future__ import annotations

import copy
import uuid
from collections.abc import Mapping
from typing import Any, TypedDict

from app.config import get_settings
from app.constants import BUDGETS
from app.intelligence.adjudication import (
    assemble_adjudication_state,
    assemble_last_turn_adjudication_state,
)
from app.intelligence.prompts import build_bounded_canon_narrative_context
from app.intelligence.voice_configs.voice_config import get_voice_params
from app.intelligence.voice_configs.voice_types import VoiceParams, VoicePreset
from app.intelligence.workflows import WorkflowCancelled
from app.models.character.character import Character
from app.models.encounter import EncounterState
from app.services.adjudication_pipeline import AdjudicationPipeline
from app.services.logger import get_logger

logger = get_logger(__name__)


class NarrationServiceError(RuntimeError):
    """Expected error at the tool/service boundary."""


class NarrationUnavailable(NarrationServiceError):
    """No inference service, or legacy pipeline invocation failed."""


class NoCommittedTurn(NarrationServiceError):
    """No eligible committed turn could be loaded."""


class ExplicitNarrationFailed(NarrationServiceError):
    """Committed narration generation or validation failed."""


class NarrationState(TypedDict):
    last_action: str
    character: dict[str, object]
    encounter: dict[str, object]
    recent_turns: list[dict[str, object]]
    world_entities: list[dict[str, object]]


def _voice_params() -> VoiceParams:
    return get_voice_params(VoicePreset.DM_VOICE, include_format=False, strict_facts=False)


def _truncate(value: Any, limit: int) -> str:
    text = str(value or "").replace("\r", " ").replace("\n", " ")
    return text if len(text) <= limit else text[: limit - 1] + "…"


def _compact_character(value: Any) -> dict[str, object]:
    if value is None:
        return {}
    character = Character.model_validate(value)
    return {
        "id": character.id,
        "identity": {
            "name": _truncate(character.identity.name, 60),
            "species_slug": character.identity.species_slug,
            "subspecies_slug": character.identity.subspecies_slug,
        },
        "progression": {
            "classes": [
                {"class_slug": _truncate(item.class_slug, 40), "level": item.level}
                for item in character.progression.classes
            ],
            "total_level": character.progression.total_level,
        },
        "hit_points": {
            "current": character.hit_points.current,
            "maximum": character.hit_points.maximum,
            "temporary": character.hit_points.temporary,
        },
        "ac": character.ac,
        "abilities": character.abilities.model_dump(mode="json"),
        "conditions": [_truncate(entry, 40) for entry in character.conditions[:10]],
    }


def _compact_encounter(value: Any) -> dict[str, object]:
    if not isinstance(value, dict):
        return {}
    encounter = EncounterState.model_validate(value)
    result: dict[str, object] = {
        "id": encounter.id,
        "round": encounter.round,
        "active_participant_id": encounter.active_participant_id,
    }
    participants: list[dict[str, object]] = []
    for participant in encounter.participants[:12]:
        entry: dict[str, object] = {
            "id": participant.id,
            "name": participant.name,
            "hp_current": participant.hp_current,
            "hp_max": participant.hp_max,
            "conditions": list(participant.conditions),
        }
        if participant.npc_profile is not None:
            entry["npc_profile"] = participant.npc_profile.model_dump(mode="json")
        participants.append(entry)
    if participants:
        result["participants"] = participants
    return result


def _compact_recent_turns(rows: Any) -> list[dict[str, object]]:
    result: list[dict[str, object]] = []
    if not isinstance(rows, list):
        return result
    for row in reversed(rows):
        if len(result) >= BUDGETS.max_recent_turns:
            break
        if not isinstance(row, dict):
            continue
        if row.get("canon") is False or (
            row.get("status") is not None and row.get("status") != "completed"
        ):
            continue
        role, content = row.get("role"), row.get("content")
        if role not in {"user", "assistant"} or not isinstance(content, str):
            continue
        result.append({"role": role, "content": _truncate(content, 500)})
    result.reverse()
    return result


def _compact_world_entities(rows: Any) -> list[dict[str, object]]:
    if not isinstance(rows, list):
        return []
    result: list[dict[str, object]] = []
    for row in rows[:12]:
        if not isinstance(row, dict) or row.get("status") != "canon":
            continue
        result.append(
            {
                key: _truncate(row.get(key), limit)
                for key, limit in (("id", 64), ("name", 100), ("kind", 40), ("notes", 240))
                if row.get(key) is not None
            }
        )
    return result


def _safe_store_call(fn: Any, default: Any) -> Any:
    try:
        return fn()
    except (AttributeError, KeyError, OSError, RuntimeError):
        return default


def _load_session_state(store: Any, session_id: str) -> tuple[Any, Any, Any]:
    character = _safe_store_call(lambda: store.get_character(session_id), None)
    encounter = _safe_store_call(lambda: store.get_encounter(session_id), None)
    messages = _safe_store_call(lambda: store.list_messages(session_id), [])
    return character, encounter, messages


def _load_latest_committed_turn(store: Any, session_id: Any) -> tuple[str, dict[str, Any]]:
    if store is None or not isinstance(session_id, str) or not session_id:
        raise NoCommittedTurn("No committed turn is available.")
    try:
        turns = store.list_committed_turns(session_id)
    except (AttributeError, KeyError, OSError, RuntimeError):
        raise NoCommittedTurn("No committed turn is available.") from None
    if not isinstance(turns, list) or not turns:
        raise NoCommittedTurn("No committed turn is available.")
    dict_turns = [turn for turn in turns if isinstance(turn, dict)]
    if not dict_turns:
        raise NoCommittedTurn("No committed turn is available.")
    dated = [turn for turn in dict_turns if turn.get("committed_at") is not None]
    latest = (
        max(dated, key=lambda turn: str(turn.get("committed_at") or "")) if dated else dict_turns[0]
    )
    identity = latest.get("identity") or latest.get("id")
    if not isinstance(identity, str) or not identity:
        raise NoCommittedTurn("No committed turn is available.")
    return identity, copy.deepcopy(latest)


def _validate_last_turn_narration(result: Any) -> str:
    if "narrator" in result.fallbacks:
        raise ValueError("Narration returned invalid output")
    reply = result.narrator.narration
    if not isinstance(reply, str) or not reply.strip():
        raise ValueError("Narration returned invalid output")
    return reply.strip()


def _record_last_turn_failure(
    store: Any, session_id: str, identity: str, exc: Exception, message_id: Any
) -> None:
    error = f"explicit narration failed: {type(exc).__name__}: {exc}"
    try:
        store.save_committed_turn_display(
            session_id,
            identity,
            status="display_failed",
            display_error=error[:2000],
            retryable=True,
            declaration_message_id=message_id,
        )
    except (AttributeError, KeyError, OSError, RuntimeError) as save_exc:
        logger.warning(
            "narrate.last_turn_display_failure",
            extra={"error_type": type(save_exc).__name__, "turn_identity": identity},
        )
    try:
        store.create_message(
            session_id,
            str(uuid.uuid4()),
            {
                "role": "assistant",
                "content": "Explicit narration failed. Retry /narrate last-turn.",
                "meta": {
                    "kind": "admin",
                    "tool": "narrate",
                    "event": "narration_retry",
                    "retryable": True,
                    "turn_identity": identity,
                },
            },
            status="completed",
        )
    except (AttributeError, KeyError, OSError, RuntimeError) as create_exc:
        logger.warning(
            "narrate.last_turn_admin_error_failed",
            extra={"error_type": type(create_exc).__name__, "turn_identity": identity},
        )


class NarrationServices:
    """Explicit tool-facing application operations; no generic repository access API.

    The context is internal wiring for migration compatibility. Expose only
    capability methods on this class to intelligence/tools consumers.
    """

    def __init__(self, context: Mapping[str, Any]) -> None:
        self._context = context

    def _resolve_pipeline(
        self, inference: Any, voice: VoiceParams, *, state_present: bool = True
    ) -> Any:
        pipeline = self._context.get("adjudication_pipeline")
        if pipeline is not None and state_present:
            return pipeline
        prompts = get_settings().prompts if state_present else None
        pipeline = AdjudicationPipeline(
            inference,
            enable_adjudication=bool(prompts and prompts.enable_adjudication),
            voice=voice,
            prompts=prompts,
        )
        message_id = self._context.get("message_id")
        pipeline.message_id = message_id if isinstance(message_id, str) else None
        return pipeline

    def _build_legacy_state(self, text: str) -> NarrationState:
        store = self._context.get("store")
        session_id = self._context.get("session_id")
        character: Any = None
        encounter: Any = None
        world_entities: list[dict[str, object]] = []
        recent_turns = _compact_recent_turns(
            self._context.get("recent_turns") or self._context.get("messages")
        )
        if store is not None and isinstance(session_id, str) and session_id:
            character, encounter, rows = _load_session_state(store, session_id)
            if not recent_turns:
                recent_turns = _compact_recent_turns(rows)
        repos = self._context.get("repos")
        world_store = self._context.get("world_store")
        if world_store is None and isinstance(repos, dict):
            world_store = repos.get("world")
        if world_store is not None:
            try:
                rows = world_store.list_entities(session_id=session_id, status="canon")
                world_entities = _compact_world_entities(rows)
            except (AttributeError, KeyError, OSError, RuntimeError) as exc:
                logger.warning(
                    "narrate.world_state_unavailable",
                    extra={"error_type": type(exc).__name__},
                )
        return {
            "last_action": _truncate(text, 800),
            "character": _compact_character(character),
            "encounter": _compact_encounter(encounter),
            "recent_turns": recent_turns,
            "world_entities": world_entities,
        }

    def narrate(self, text: str) -> dict[str, Any]:
        """Legacy open-ended narration, preserving legacy fallbacks and metadata."""
        inference = self._context.get("inference")
        if inference is None:
            raise NarrationUnavailable("Narration service is unavailable.")
        voice = _voice_params()
        state = self._build_legacy_state(text)
        state_present = any(
            (
                state["character"],
                state["encounter"],
                state["recent_turns"],
                state["world_entities"],
            )
        )
        typed_state = assemble_adjudication_state(
            text,
            action_evidence=[],
            encounter=state["encounter"],
            character=state["character"],
            player_intent={
                "narration_contract": "legacy",
                "recent_turns": state["recent_turns"],
                "world_entities": state["world_entities"],
            },
        )
        pipeline = self._resolve_pipeline(inference, voice, state_present=state_present)
        try:
            result = pipeline.run(typed_state, voice=voice)
        except (AttributeError, TypeError) as exc:
            logger.exception("narrate.pipeline_failed")
            raise NarrationUnavailable("Narration service is unavailable.") from exc
        meta: dict[str, Any] = {"tool": "narrate"}
        if "adjudicator" not in result.fallbacks:
            meta["adjudication"] = result.adjudication.model_dump(mode="json")
        if result.fallbacks and state_present:
            meta["fallbacks"] = list(result.fallbacks)
        return {"text": str(result.narrator.narration).rstrip(), "meta": meta}

    def narrate_last_turn(self) -> dict[str, Any]:
        """Describe committed mechanics; do not modify the committed outcome."""
        store = self._context.get("store")
        session_id = self._context.get("session_id")
        inference = self._context.get("inference")
        if inference is None:
            raise NarrationUnavailable("Narration service is unavailable.")
        identity, committed_copy = _load_latest_committed_turn(store, session_id)
        assert isinstance(session_id, str)  # established by committed-turn loader
        voice = _voice_params()
        payload = committed_copy.get("turn")
        payload = payload if isinstance(payload, dict) else {}
        character, encounter, rows = _load_session_state(store, session_id)
        canonical = build_bounded_canon_narrative_context(rows)
        outcomes = payload.get("outcomes")
        evidence = copy.deepcopy(outcomes[:20]) if isinstance(outcomes, list) else []
        state = assemble_last_turn_adjudication_state(
            committed_copy,
            action_evidence=evidence,
            encounter=_compact_encounter(encounter),
            character=_compact_character(character),
        )
        intent = dict(state.player_intent)
        intent["canonical_narrative"] = canonical
        intent["narration_contract"] = "last-turn"
        state = state.model_copy(update={"player_intent": intent})
        pipeline = self._resolve_pipeline(inference, voice)
        # Preserve the previous last-turn behavior: update even injected pipelines.
        message_id = self._context.get("message_id")
        pipeline.message_id = message_id if isinstance(message_id, str) else None
        try:
            result = pipeline.run(state, voice=voice)
            reply = _validate_last_turn_narration(result)
        except WorkflowCancelled:
            raise
        except (
            AttributeError,
            KeyError,
            OSError,
            RuntimeError,
            TimeoutError,
            ConnectionError,
            TypeError,
            ValueError,
        ) as exc:
            _record_last_turn_failure(store, session_id, identity, exc, message_id)
            raise ExplicitNarrationFailed("explicit narration failed") from None
        return {
            "text": reply,
            "meta": {
                "tool": "narrate",
                "turn_identity": identity,
                "narration_source": "committed_turn",
                "kind": "narrative",
            },
        }
