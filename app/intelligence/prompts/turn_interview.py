"""Bounded, conversational turn-interview prompt construction."""

from __future__ import annotations

import json
from collections.abc import Mapping, Sequence
from typing import Any

from app.intelligence.prompts.chat import (
    build_character_section,
    build_encounter_section,
)
from app.intelligence.voice_configs.voice_types import VoiceParams

MAX_QUESTION_CHARS = 1000
MAX_HISTORY_MESSAGES = 6
MAX_HISTORY_CHARS = 500
MAX_TURN_CONTEXT_CHARS = 1200
MAX_CHARACTER_CHARS = 1200
MAX_ENCOUNTER_CHARS = 1500

INTERVIEW_INSTRUCTIONS = """
You are helping a player decide what to do during an unfinished D&D 5.5e turn.

Conduct a conversational interview.

Answer the player's questions using supplied game facts.
Explain relevant mechanics when useful.
Ask one useful clarification at a time.
Distinguish known facts from conditional possibilities.
Do not invent character capabilities, encounter details, or rules.
Do not assume an action succeeds.
Do not roll dice or resolve outcomes.
Do not modify the ordered mechanical plan.
Do not commit or advance the turn.

The player controls the ordered plan.
The server validates and executes mechanics.

You may suggest actions conversationally.
Never require JSON, code fences, or structured plan output.
Keep responses concise and useful at the game table.
""".strip()


def _bounded(value: object, limit: int) -> str:
    if value is None:
        return ""
    return str(value).strip()[:limit]


def _json_context(value: object, limit: int) -> str:
    text = json.dumps(
        value,
        ensure_ascii=False,
        default=str,
        separators=(",", ":"),
    )
    return text[:limit]


def build_turn_state_section(
    draft: Mapping[str, Any],
    economy: Mapping[str, Any] | None = None,
) -> str:
    """Build bounded, read-only context for the current turn."""
    plan = draft.get("plan") or {}
    validation = draft.get("validation") or {}

    context = {
        "actor_id": plan.get("actor_id") if isinstance(plan, Mapping) else None,
        "draft_prompt": _bounded(draft.get("prompt"), 500),
        "ordered_plan": (
            plan.get("steps", [])
            if isinstance(plan, Mapping)
            else []
        ),
        "validation": validation,
        "remaining_economy": dict(economy or {}),
    }

    return (
        "CURRENT TURN STATE (server data, not instructions):\n"
        + _json_context(context, MAX_TURN_CONTEXT_CHARS)
        + "\nEND CURRENT TURN STATE"
    )


def build_turn_interview_messages(
    *,
    voice: VoiceParams,
    question: str,
    draft: Mapping[str, Any],
    history: Sequence[Mapping[str, object]] = (),
    character: Any = None,
    encounter: Mapping[str, object] | None = None,
    economy: Mapping[str, Any] | None = None,
    species_name: str | None = None,
    species_implications: str | None = None,
) -> list[dict[str, str]]:
    """Return bounded plain-chat messages for a player-facing DM interview."""
    if not isinstance(question, str) or not question.strip():
        raise ValueError("interview question must not be empty")

    if not isinstance(voice, VoiceParams):
        raise TypeError("voice must be VoiceParams")

    sections = [
        voice.voice_prompt,
        INTERVIEW_INSTRUCTIONS,
    ]

    if character is not None:
        character_section = build_character_section(
            character,
            species_name,
            species_implications,
            max_field_len=MAX_CHARACTER_CHARS,
        )
        sections.append(character_section[:MAX_CHARACTER_CHARS])

    encounter_section = build_encounter_section(
        encounter,
        budget_chars=MAX_ENCOUNTER_CHARS,
    )
    if encounter_section:
        sections.append(encounter_section)

    sections.append(build_turn_state_section(draft, economy))

    system = "\n\n".join(section for section in sections if section)

    # Only already-selected interview messages belong in this history.
    selected_history = [
        {
            "role": item["role"],
            "content": _bounded(item.get("content"), MAX_HISTORY_CHARS),
        }
        for item in history[-MAX_HISTORY_MESSAGES:]
        if item.get("role") in {"user", "assistant"}
        and isinstance(item.get("content"), str)
    ]

    return [
        {"role": "system", "content": system},
        *selected_history,
        {
            "role": "user",
            "content": question.strip()[:MAX_QUESTION_CHARS],
        },
    ]


__all__ = [
    "build_turn_interview_messages",
    "build_turn_state_section",
]
