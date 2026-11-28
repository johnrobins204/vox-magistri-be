# app/intelligence/tools/narrate.py
"""
`/narrate` tool (REQ-0008, SPEC-0007 WP-4).

Builds the DM narrator prompt from the user's text and the `dm_voice` / verbosity
settings, then produces the reply through the injected `inference` service
(`context["inference"].generate(prompt)`). The prompt is not put in `meta` and not logged.
"""

from __future__ import annotations

from typing import Any

from app.config import get_settings
from app.intelligence.prompt_builders import NarratorVoiceParams, build_narrator_prompt
from app.intelligence.tools import ToolError

NAME = "narrate"
DESCRIPTION = "Describe what happens next in the story."

USAGE = "/narrate <what happens>"
GUIDE_HINT = (
    "the player wants the story to move on. "
    "E.g. 'I want to see what the goblins do next' -> /narrate the goblins ambush the wagon."
)
HELP = f"Usage: {USAGE} — narrate what happens next in the scene."

_INFERENCE_MISSING = "Narration service is unavailable."


def run(args: str, context: dict) -> dict[str, Any]:
    text = (args or "").strip()
    if not text:
        raise ToolError(f"Usage: {USAGE}")
    if text.lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}

    inference = context.get("inference")
    if inference is None:
        raise ToolError(_INFERENCE_MISSING)

    prompt = _build_prompt(text)
    reply = inference.generate(prompt)
    return {"text": str(reply).rstrip(), "meta": {"tool": NAME}}


def _build_prompt(text: str) -> str:
    p = get_settings().prompts
    params = NarratorVoiceParams(
        tone=p.dm_voice.tone,
        dm_persona=p.dm_voice.persona,
        verbosity=p.verbosity_default,
        sensory_focus=p.dm_voice.sensory_focus,
        consequence_level=p.dm_voice.consequence_level,
    )
    return build_narrator_prompt(text, params, None)