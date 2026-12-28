# app/intelligence/tools/narrate.py
"""
/narrate tool (REQ-0008, SPEC-0007 WP-4).

Command adapter for normal and committed-turn narration.
Delegates narration work through the injected ToolServices.narration facade.
"""

from __future__ import annotations

from typing import Any

from app.intelligence.tools.sdk import ToolContext, ToolError
from app.type_defs import NarrateToolContext, NarrateToolResult

NAME = "narrate"
DESCRIPTION = "Describe what happens next in the story."

USAGE = "Usage: /narrate <what happens>"
GUIDE_HINT = (
    "the player wants the story to move on. "
    "E.g. 'I want to see what the goblins do next' -> /narrate the goblins ambush the wagon."
)
HELP = f"{USAGE} — narrate what happens next in the scene."

_INFERENCE_MISSING = "Narration service is unavailable."


def run(
    args: str,
    context: ToolContext | NarrateToolContext,
) -> NarrateToolResult:
    text = (args or "").strip()

    if not text:
        raise ToolError(USAGE)

    if not context:
        raise ToolError("Narration context is unavailable.")

    if text.lower() == "help":
        return {
            "text": HELP,
            "meta": {"tool": NAME, "help": True},
        }

    if isinstance(context, ToolContext):
        services = context.services
        raw_ctx: dict[str, Any] = context.raw or {}
    else:
        services = context.get("services")
        raw_ctx = dict(context)

    if services is None or services.narration is None:
        raise ToolError(_INFERENCE_MISSING)

    return services.narration.narrate(text, context=raw_ctx)
