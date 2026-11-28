# app/intelligence/tools/<tool_name>.py
"""
/<tool_name> tool: <one-sentence summary>.

Parsing, validation, domain logic, and rendering are pure and run before any rng/state access.
Reads only from injected `context`; makes no LLM calls, file I/O, or store writes.
"""

from __future__ import annotations

from typing import Any

from app.intelligence.tools import ToolError
from app.type_defs import MessageKind

NAME = "<tool_name>"
DESCRIPTION = "<One-line description for the tool picker>"
USAGE = "/<tool_name> <args>"
GUIDE_HINT = "<When the DM advisor should suggest this tool and an example>"
HELP = f"Usage: {USAGE} — <concise explanation of behavior and limits>."
MESSAGE_KIND = MessageKind.ADMIN  # or MessageKind.NARRATIVE if output belongs in story log
# TOOL_SCHEMA = ...  # optional structured schema for callers using intent resolution


def run(args: str, context: dict[str, Any]) -> dict[str, Any]:
    cleaned = (args or "").strip()
    if cleaned.lower() == "help":
        return {"text": HELP, "meta": {"tool": NAME, "help": True}}

    # 1. Resolve structured intent (if caller pre-resolved TOOL_SCHEMA) or parse raw `args`.
    # 2. Validate inputs and required `context` dependencies (`reference`, `character`, `rng`).
    #    Raise `ToolError(...)` with clean, user-ready text on any invalid input or missing data.
    # 3. Execute pure domain logic and render display-ready `"text"`.
    # 4. Emit all structured data callers/UI might need in `"meta"` so nobody parses `"text"`.
    return {
        "text": "...",
        "meta": {"tool": NAME},
    }