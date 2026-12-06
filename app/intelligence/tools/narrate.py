# app/intelligence/tools/narrate.py
"""
`/narrate` tool (REQ-0008, SPEC-0007 WP-4).

Builds the DM narrator prompt from the user's text and the `dm_voice` / verbosity
settings, then produces the reply through the injected `inference` service
(`context["inference"].generate(prompt)`). The prompt is not put in `meta` and not logged.
"""

from __future__ import annotations

import json
from typing import Any

from app.config import get_settings
from app.intelligence.adjudication import proposed_character_mutations
from app.intelligence.prompt_builders import (
    NarratorVoiceParams,
    build_adjudicator_prompt,
    build_narrator_prompt,
)
from app.intelligence.tools import ToolError
from app.schemas.adjudication import parse_adjudication_json
from app.services.logger import get_logger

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


def run(args: str, context: dict) -> dict[str, Any]:
    text = (args or "").strip()
    if not text:
        raise ToolError(f"{USAGE}")
    if text.lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}

    inference = context.get("inference")
    if inference is None:
        raise ToolError(_INFERENCE_MISSING)

    params = _voice_params()
    state = _build_adjudication_state(text, context)
    outcome = None
    ruling_text = "No mechanical adjudication required."
    settings = get_settings()
    state_present = bool(
        state.get("character")
        or state.get("encounter")
        or state.get("recent_turns")
        or state.get("world_entities")
    )

    if settings.prompts.enable_adjudication and state_present:
        try:
            outcome = parse_adjudication_json(inference.generate(build_adjudicator_prompt(state)))
            ruling_text = json.dumps(
                outcome.model_dump(mode="json"),
                separators=(",", ":"),
                sort_keys=True,
            )
        except Exception as exc:
            logger.warning(
                "narrate.adjudication_fallback",
                extra={"error_type": type(exc).__name__},
            )

    prompt = build_narrator_prompt(ruling_text, params, player_intent=text)
    reply = inference.generate(prompt)
    meta: dict[str, Any] = {"tool": NAME}
    if outcome is not None:
        meta["adjudication"] = outcome.model_dump(mode="json")
        meta["proposed_character_mutations"] = proposed_character_mutations(outcome)
    return {"text": str(reply).rstrip(), "meta": meta}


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
    if not isinstance(value, dict):
        return {}
    keys = (
        "id",
        "name",
        "level",
        "char_class",
        "hp_current",
        "hp_max",
        "ac",
        "conditions",
    )
    result: dict[str, object] = {}
    for key in keys:
        item = value.get(key)
        if key in {"id", "name", "char_class"} and item is not None:
            result[key] = _truncate(item, 80)
        elif key == "conditions" and isinstance(item, list):
            result[key] = [_truncate(entry, 40) for entry in item[:10]]
        elif item is not None:
            result[key] = item
    return result


def _compact_encounter(value: Any) -> dict[str, object]:
    if not isinstance(value, dict):
        return {}
    result: dict[str, object] = {}
    for key in ("id", "round", "active_participant_id"):
        item = value.get(key)
        if item is not None:
            result[key] = item
    participants = value.get("participants")
    if isinstance(participants, list):
        compact: list[dict[str, object]] = []
        for participant in participants[:12]:
            if not isinstance(participant, dict):
                continue
            compact.append(
                {
                    key: participant.get(key)
                    for key in ("id", "name", "hp_current", "hp_max", "conditions")
                    if participant.get(key) is not None
                }
            )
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
            if callable(getattr(store, "get_character", None)):
                character = store.get_character(session_id)
            if callable(getattr(store, "get_encounter", None)):
                encounter = store.get_encounter(session_id)
            if callable(getattr(store, "list_messages", None)):
                rows = store.list_messages(session_id)
                store_turns = _compact_recent_turns(rows)
                if not recent_turns:
                    recent_turns = store_turns
        except Exception as exc:
            logger.warning(
                "narrate.state_unavailable",
                extra={"error_type": type(exc).__name__},
            )

    repos = context.get("repos")
    world_store = context.get("world_store")
    if world_store is None and isinstance(repos, dict):
        world_store = repos.get("world")
    if world_store is not None and callable(getattr(world_store, "list_entities", None)):
        try:
            world_entities = _compact_world_entities(
                world_store.list_entities(session_id=session_id, status="canon")
            )
        except Exception as exc:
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


def _build_prompt(text: str) -> str:
    return build_narrator_prompt(
        "No mechanical adjudication required.",
        _voice_params(),
        player_intent=text,
    )
