# intelligence/tools/monster.py
"""
`/monster` tool (SPEC-0018 WP-7; ADR-0012, PAT-ARCH-011, PAT-ARCH-009).

Looks up a creature through `ToolServices.reference`. A hit is rendered by
`render_stat_block` with no LLM call. A true miss makes one flagged training
call via `ToolServices.inference`.
"""

from __future__ import annotations

from typing import Any

from app.intelligence.monster_blocks import render_stat_block
from app.intelligence.prompts import build_monster_prompt
from app.intelligence.tools.sdk import ToolContext, ToolError
from app.services.logger import get_logger
from app.type_defs import InferenceRole

logger = get_logger(__name__)

NAME = "monster"
DESCRIPTION = "Look up a monster's stat block."

USAGE = "Usage: /monster <name> [2014|2024]: the player asks about a creature's stats."
GUIDE_HINT = (
    "e.g. /monster goblin or /monster goblin 2014. "
    "A monster in the SRD catalog is shown as its stat block; a 2014 or 2024 token picks the "
    "edition. A monster not in the catalog gets a general-knowledge answer, marked as not "
    "checked against the SRD monster text."
)
HELP = (
    f"{USAGE} — look up an SRD monster stat block (optional 2014 or 2024 edition), "
    "or fall back to general D&D knowledge if not in the catalog."
)


def run(args: str, context: ToolContext | dict[str, Any]) -> dict[str, Any]:
    text = (args or "").strip()
    if not text:
        raise ToolError(USAGE)
    if text.lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}

    if isinstance(context, ToolContext):
        services = context.services
        message_id = context.message_id
    else:
        services = context.get("services")
        raw_mid = context.get("message_id")
        message_id = raw_mid if isinstance(raw_mid, str) else None

    creature = None
    if services is not None and services.reference is not None:
        creature = services.reference.find_creature(text)

    if creature is not None:
        rendered = render_stat_block(creature)
        logger.info(
            "monster.lookup",
            extra={"source": "creatures", "creature_count": 1, "rendered_chars": len(rendered)},
        )
        return {
            "text": rendered,
            "meta": {"tool": NAME, "source": "creatures", "creature_ids": [creature.id]},
        }

    if services is None or services.inference is None:
        raise ToolError("Monster lookup service is unavailable.")

    reply = services.inference.generate_text(
        build_monster_prompt(text),
        role=InferenceRole.NARRATION,
        message_id=message_id,
    )
    logger.info(
        "monster.lookup",
        extra={"source": "training", "creature_count": 0, "rendered_chars": 0},
    )
    return {
        "text": reply.rstrip(),
        "meta": {"tool": NAME, "source": "training", "creature_ids": []},
    }
