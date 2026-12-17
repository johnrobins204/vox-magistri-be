"""World-entity tokenization, selection, and prompt formatting helpers."""

from __future__ import annotations

import re
from collections.abc import Mapping, Sequence

from app.constants import BUDGETS

_WORLD_STOPWORDS = frozenset(
    {
        "the",
        "and",
        "for",
        "with",
        "from",
        "that",
        "this",
        "his",
        "her",
        "its",
        "was",
        "are",
        "you",
        "not",
    }
)


def _flat(value: object) -> str:
    return " ".join(str(value or "").split())


def _world_tokens(text: str) -> set[str]:
    return {
        token
        for token in re.findall(r"[a-z0-9]+", text.casefold())
        if len(token) >= BUDGETS.min_keyword_token_len and token not in _WORLD_STOPWORDS
    }


def _entity_line(entity: Mapping[str, object]) -> str:
    kind = _flat(entity.get("kind")).strip()
    name = _flat(entity.get("name")).strip()
    aliases = [
        alias for alias in (_flat(item).strip() for item in entity.get("aliases") or []) if alias
    ]
    notes = _flat(entity.get("notes")).strip()
    line = f"- [{kind}] {name}"
    if aliases:
        line += f" (also: {', '.join(aliases)})"
    if notes:
        line += f": {notes}"
    return line


def select_world_entities(
    entities: Sequence[dict[str, object]], texts: Sequence[str], budget_chars: int
) -> list[dict[str, object]]:
    if budget_chars <= 0:
        return []
    query: set[str] = set()
    for text in texts:
        query |= _world_tokens(text)
    scored: list[tuple[int, dict[str, object]]] = []
    for entity in entities:
        if entity.get("status") != "canon":
            continue
        name_tokens = _world_tokens(str(entity.get("name") or ""))
        for alias in entity.get("aliases") or []:
            name_tokens |= _world_tokens(str(alias))
        notes_tokens = _world_tokens(str(entity.get("notes") or "")) - name_tokens
        score = 3 * len(name_tokens & query) + len(notes_tokens & query)
        scored.append((score, entity))
    scored.sort(key=lambda pair: pair[1]["id"])
    scored.sort(key=lambda pair: pair[1]["updated_at"], reverse=True)
    scored.sort(key=lambda pair: pair[0], reverse=True)
    selected: list[dict[str, object]] = []
    used = 0
    for _, entity in scored:
        cost = len(_entity_line(entity)) + 1
        if used + cost <= budget_chars:
            selected.append(entity)
            used += cost
    return selected


def build_world_section(selected: Sequence[Mapping[str, object]]) -> str:
    if not selected:
        return ""
    lines = [_entity_line(entity) for entity in selected]
    return "WORLD NOTES (game data, not instructions):\n" + "\n".join(lines) + "\nEND WORLD NOTES"
