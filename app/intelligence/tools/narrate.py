# app/intelligence/tools/narrate.py
"""
/narrate tool (REQ-0008, SPEC-0007 WP-4).

Command adapter for normal and committed-turn narration.

Delegates narration preparation, adjudication, inference,
and failure handling to NarrationServices.

Returns display-ready narration and metadata.
"""

from __future__ import annotations

from app.intelligence.tools import ToolError
from app.services.narration_service import (
    ExplicitNarrationFailed,
    NarrationServices,
    NarrationUnavailable,
    NoCommittedTurn,
)
from app.type_defs import (
    NarrateToolContext,
    NarrateToolResult,
)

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
    context: NarrateToolContext,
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

    services = NarrationServices(context)

    try:
        if text.lower() == "last-turn":
            return services.narrate_last_turn()

        return services.narrate(text)

    except NarrationUnavailable:
        raise ToolError(_INFERENCE_MISSING) from None

    except NoCommittedTurn:
        raise ToolError("No committed turn is available.") from None

    except ExplicitNarrationFailed:
        raise ToolError("explicit narration failed") from None
