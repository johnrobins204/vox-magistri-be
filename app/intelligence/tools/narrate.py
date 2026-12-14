# app/intelligence/tools/narrate.py
"""
`/narrate` tool (REQ-0008, SPEC-0007 WP-4).

Builds the DM narrator prompt from the user's text and the `dm_voice` / verbosity
settings, then produces the reply through the injected `inference` service
through its registered workflow submission boundary. The prompt is not put in `meta`
and not logged.
"""

from __future__ import annotations

import copy
import uuid
from typing import Any

from app.config import get_settings
from app.intelligence.adjudication import (
    assemble_adjudication_state,
    assemble_last_turn_adjudication_state,
)
from app.intelligence.prompts import (
    NarratorVoiceParams,
    build_bounded_canon_narrative_context,
)
from app.intelligence.tools import ToolError
from app.intelligence.workflows import WorkflowSubmission
from app.models.character.character import Character
from app.models.encounter import EncounterState
from app.services.adjudication_pipeline import AdjudicationPipeline
from app.services.logger import get_logger
from app.type_defs import (
    NarrateToolContext,
    NarrateToolResult,
)

logger = get_logger(__name__)

NAME = "narrate"
DESCRIPTION = "Describe what happens next in the story."

USAGE = "Usage: /narrate <what happens>"
GUIDE_HINT = (
    "the player wants the story to move on. "
    "E.g. 'I want to see what the goblins do next' -> /narrate the goblins ambush the wagon."
)
HELP = f"{USAGE} — narrate what happens next in the scene."

_INFERENCE_MISSING = "Narration service is unavailable."


class _RegisteredNarrationInference:
    def __init__(self, inference: object, message_id: str | None) -> None:
        self._inference = inference
        self._message_id = message_id

    def generate(self, prompt: str) -> str:
        return self._inference.submit_workflow(
            WorkflowSubmission(
                workflow="plain_chat",
                input={"messages": [{"role": "user", "content": prompt}]},
            ),
            message_id=self._message_id,
        ).text


def run(args: str, context: NarrateToolContext) -> NarrateToolResult:
    text = (args or "").strip()
    if not text:
        raise ToolError(f"{USAGE}")
    if text.lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}
    if text.lower() == "last-turn":
        return _run_last_turn(context)

    inference = context.get("inference")
    if inference is None:
        raise ToolError(_INFERENCE_MISSING)
    message_id = context.get("message_id")
    workflow_message_id = message_id if isinstance(message_id, str) else None

    params = _voice_params()
    state = _build_adjudication_state(text, context)
    state_present = bool(
        state.get("character")
        or state.get("encounter")
        or state.get("recent_turns")
        or state.get("world_entities")
    )
    typed_state = assemble_adjudication_state(
        text,
        action_evidence=[],
        encounter=state.get("encounter") if isinstance(state.get("encounter"), dict) else {},
        character=state.get("character") if isinstance(state.get("character"), dict) else {},
        player_intent={
            "narration_contract": "legacy",
            "recent_turns": state.get("recent_turns", []),
            "world_entities": state.get("world_entities", []),
        },
    )
    pipeline = context.get("adjudication_pipeline")
    if pipeline is None:
        if state_present:
            pipeline = AdjudicationPipeline(
                inference,
                enable_adjudication=bool(get_settings().prompts.enable_adjudication),
                voice=params,
                prompts=get_settings().prompts,
            )
        else:
            pipeline = AdjudicationPipeline(
                _RegisteredNarrationInference(inference, workflow_message_id),
                enable_adjudication=False,
                voice=params,
            )
    elif not state_present:
        pipeline = AdjudicationPipeline(
            _RegisteredNarrationInference(inference, workflow_message_id),
            enable_adjudication=False,
            voice=params,
        )

    try:
        result = pipeline.run(typed_state, params)
    except (AttributeError, TypeError) as exc:
        raise ToolError(_INFERENCE_MISSING) from exc
    reply = result.narrator.narration.rstrip()
    meta: dict[str, Any] = {"tool": NAME}
    if "adjudicator" not in result.fallbacks:
        meta["adjudication"] = result.adjudication.model_dump(mode="json")
    elif result.fallbacks and state_present:
        meta["fallbacks"] = list(result.fallbacks)
    return {"text": str(reply).rstrip(), "meta": meta}


def _run_last_turn(context: NarrateToolContext) -> NarrateToolResult:
    store = context.get("store")
    session_id = context.get("session_id")
    inference = context.get("inference")
    if inference is None:
        raise ToolError(_INFERENCE_MISSING)
    if store is None or not isinstance(session_id, str) or not session_id:
        raise ToolError("No committed turn is available.")
    try:
        turns = store.list_committed_turns(session_id)
    except (AttributeError, KeyError, OSError, RuntimeError):
        raise ToolError("No committed turn is available.") from None
    if not isinstance(turns, list) or not turns:
        raise ToolError("No committed turn is available.")

    def committed_key(turn: Any) -> str:
        if not isinstance(turn, dict):
            return ""
        value = turn.get("committed_at")
        return str(value) if value is not None else ""

    dict_turns = [turn for turn in turns if isinstance(turn, dict)]
    if not dict_turns:
        raise ToolError("No committed turn is available.")
    dated = [turn for turn in dict_turns if turn.get("committed_at") is not None]
    latest = max(dated, key=committed_key) if dated else dict_turns[0]
    identity = latest.get("identity") or latest.get("id")
    if not isinstance(identity, str) or not identity:
        raise ToolError("No committed turn is available.")

    committed_copy = copy.deepcopy(latest)
    turn_payload = committed_copy.get("turn")
    turn_payload = turn_payload if isinstance(turn_payload, dict) else {}
    try:
        character = store.get_character(session_id)
    except (AttributeError, KeyError, OSError, RuntimeError):
        character = None
    try:
        encounter = store.get_encounter(session_id)
    except (AttributeError, KeyError, OSError, RuntimeError):
        encounter = None
    try:
        rows = store.list_messages(session_id)
    except (AttributeError, KeyError, OSError, RuntimeError):
        rows = []
    canonical = build_bounded_canon_narrative_context(rows)

    params = _voice_params()
    evidence = (
        copy.deepcopy(turn_payload.get("outcomes"))
        if isinstance(turn_payload.get("outcomes"), list)
        else []
    )[:20]
    state = assemble_last_turn_adjudication_state(
        committed_copy,
        action_evidence=evidence,
        encounter=_compact_encounter(encounter),
        character=_compact_character(character),
    )
    intent = dict(state.player_intent)
    intent["canonical_narrative"] = canonical
    intent["narration_contract"] = "last-turn"
    # Replace the copied intent value without mutating the committed turn or store.
    state = state.model_copy(update={"player_intent": intent})
    pipeline = context.get("adjudication_pipeline")
    if pipeline is None:
        pipeline = AdjudicationPipeline(
            inference,
            enable_adjudication=bool(get_settings().prompts.enable_adjudication),
            voice=params,
            prompts=get_settings().prompts,
        )
    try:
        result = pipeline.run(state, params)
        if "narrator" in result.fallbacks:
            raise ValueError("Narration returned invalid output")
        reply = result.narrator.narration
        if not isinstance(reply, str) or not reply.strip():
            raise ValueError("Narration returned invalid output")
        reply = reply.strip()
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
        error = f"explicit narration failed: {type(exc).__name__}: {exc}"
        try:
            store.save_committed_turn_display(
                session_id,
                identity,
                status="display_failed",
                display_error=error[:2000],
                retryable=True,
                declaration_message_id=context.get("message_id"),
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
        raise ToolError("explicit narration failed") from None

    meta = {
        "tool": NAME,
        "turn_identity": identity,
        "narration_source": "committed_turn",
        "kind": "narrative",
    }
    return {"text": reply, "meta": meta}


def _voice_params() -> NarratorVoiceParams:
    p = get_settings().prompts
    return NarratorVoiceParams(
        tone=p.dm_voice.tone,
        dm_persona=p.dm_voice.persona,
        verbosity=p.verbosity_default,
        sensory_focus=p.dm_voice.sensory_focus,
        consequence_level=p.dm_voice.consequence_level,
    )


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
                {
                    "class_slug": _truncate(item.class_slug, 40),
                    "level": item.level,
                }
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
    compact: list[dict[str, object]] = []
    for participant in encounter.participants[:12]:
        item: dict[str, object] = {
            "id": participant.id,
            "name": participant.name,
            "hp_current": participant.hp_current,
            "hp_max": participant.hp_max,
            "conditions": list(participant.conditions),
        }
        if participant.npc_profile is not None:
            item["npc_profile"] = participant.npc_profile.model_dump(mode="json")
        compact.append(item)
    if compact:
        result["participants"] = compact
    return result


def _compact_recent_turns(rows: Any) -> list[dict[str, object]]:
    recent_turns: list[dict[str, object]] = []
    if not isinstance(rows, list):
        return recent_turns
    for row in reversed(rows):
        if len(recent_turns) >= 6:
            break
        if not isinstance(row, dict):
            continue
        if row.get("canon") is False or (
            row.get("status") is not None and row.get("status") != "completed"
        ):
            continue
        role = row.get("role")
        content = row.get("content")
        if role not in {"user", "assistant"} or not isinstance(content, str):
            continue
        recent_turns.append({"role": role, "content": _truncate(content, 500)})
    recent_turns.reverse()
    return recent_turns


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


def _build_adjudication_state(text: str, context: dict) -> dict[str, object]:
    store = context.get("store")
    session_id = context.get("session_id")
    character: object = None
    encounter: object = None
    world_entities: list[dict[str, object]] = []
    recent_turns = _compact_recent_turns(context.get("recent_turns") or context.get("messages"))
    if store is not None and isinstance(session_id, str) and session_id:
        try:
            character = store.get_character(session_id)
            encounter = store.get_encounter(session_id)
            rows = store.list_messages(session_id)
            store_turns = _compact_recent_turns(rows)
            if not recent_turns:
                recent_turns = store_turns
        except (AttributeError, KeyError, OSError, RuntimeError) as exc:
            logger.warning(
                "narrate.state_unavailable",
                extra={"error_type": type(exc).__name__},
            )

    repos = context.get("repos")
    world_store = context.get("world_store")
    if world_store is None and isinstance(repos, dict):
        world_store = repos.get("world")
    if world_store is not None:
        try:
            world_entities = _compact_world_entities(
                world_store.list_entities(session_id=session_id, status="canon")
            )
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
