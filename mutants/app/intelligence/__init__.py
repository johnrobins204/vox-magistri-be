# intelligence/__init__.py
"""
Intelligence package: LLM client, prompt builders, and tool discovery/handler.

This refactor organizes the intelligence layer into:
- client.py        : Intelligence client protocol + concrete Ollama client
- prompts/         : Canonical prompt construction facade and implementations
- tools/__init__   : Lightweight discovery helpers for intelligence.tools
- tool_handler.py  : Safe tool invocation and payload parsing

The package intentionally keeps imports light and provides clear extension points
for voice configs and tool modules.
"""

__all__ = ["client", "prompts", "tools", "tool_handler"]

from app.intelligence import (
    client,
    prompts,
    tool_handler,
)

from . import tools
