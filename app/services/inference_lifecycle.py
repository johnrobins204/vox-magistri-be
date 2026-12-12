"""Pure state classification for queued inference jobs."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class JobDispatch:
    name: str | None
    args: str | None
    narrate: bool
    use_tool: bool


def classify_job_dispatch(
    name: str | None,
    args: str | None,
    registered_tools: frozenset[str],
) -> JobDispatch:
    """Classify one parsed command without consulting stores or model transports."""
    narrate = name == "narrate" and bool((args or "").strip())
    use_tool = name is not None and (not narrate or name in registered_tools)
    return JobDispatch(name=name, args=args, narrate=narrate, use_tool=use_tool)
