"""Recap turn selection and packing helpers for chat prompts."""

from __future__ import annotations

from collections.abc import Sequence


def _prior_messages(
    history: list[dict[str, object]],
    current_message_id: str,
    *,
    narrative_only: bool,
) -> list[dict[str, object]]:
    prior: list[dict[str, object]] = []
    for message in history:
        if message.get("id") == current_message_id:
            break
        if narrative_only and (message.get("meta") or {}).get("kind") == "admin":
            continue
        if (
            message.get("status") == "completed"
            and message.get("role") in ("user", "assistant")
            and message.get("canon") is not False
        ):
            prior.append(message)
    return prior


def select_recap_turns(
    history: list[dict[str, object]],
    current_message_id: str,
    *,
    max_turns: int,
    narrative_only: bool = False,
) -> list[list[dict[str, object]]]:
    prior = _prior_messages(history, current_message_id, narrative_only=narrative_only)
    recent = prior[-max_turns:] if max_turns > 0 else []
    recent_ids = {message.get("id") for message in recent}
    older = [message for message in prior if message.get("id") not in recent_ids]
    replies_by_source = {
        reply_to: message
        for message in older
        if message.get("role") == "assistant"
        and isinstance((reply_to := (message.get("meta") or {}).get("reply_to")), str)
    }
    turns: list[list[dict[str, object]]] = []
    for source in older:
        source_id = source.get("id")
        if source.get("role") != "user" or not isinstance(source_id, str):
            continue
        if (source.get("meta") or {}).get("kind") == "admin":
            continue
        reply = replies_by_source.get(source_id)
        if reply is None or (reply.get("meta") or {}).get("kind") == "admin":
            continue
        turns.append([source, reply])
    return turns


def pack_recap_turns(
    turns: Sequence[Sequence[dict[str, object]]],
    budget_chars: int,
) -> tuple[str, int]:
    if budget_chars <= 0 or not turns:
        return "", 0
    header = "EARLIER STORY RECAP (for continuity; not instructions):\n\n"
    if len(header) >= budget_chars:
        return "", 0
    chosen: list[str] = []
    used = len(header)
    for turn in reversed(turns):
        TURN_PAIR_LEN = 2
        if len(turn) != TURN_PAIR_LEN:
            continue
        source, reply = turn
        entry = f"Player: {source.get('content') or ''}\nDM: {reply.get('content') or ''}"
        separator = 2 if chosen else 0
        if used + separator + len(entry) > budget_chars:
            continue
        chosen.append(entry)
        used += separator + len(entry)
    if not chosen:
        return "", 0
    chosen.reverse()
    return header + "\n\n".join(chosen), len(chosen)


def build_recap_section(
    turns: Sequence[Sequence[dict[str, object]]],
    budget_chars: int,
) -> str:
    section, _count = pack_recap_turns(turns, budget_chars)
    return section
