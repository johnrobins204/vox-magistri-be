"""Pure creature name and edition lookup over reference catalogs."""

from __future__ import annotations

import difflib
import re
from collections.abc import Sequence

from app.reference.creatures import Creature


class CreatureLookupError(ValueError):
    """Creature lookup is ambiguous or has close-match suggestions."""


_EDITION_TOKEN = {"2014": "5e", "2024": "5.5e"}

_LIST_LIMIT = 5

_SUGGEST_LIMIT = 3

_SUGGEST_CUTOFF = 0.8

def find_creature(query: str, creatures: Sequence[Creature]) -> Creature | None:
    """Exact normalized name, then substring; a trailing 2014/2024 token limits the edition.

    Several distinct names raise CreatureLookupError; no match raises CreatureLookupError with difflib
    suggestions when any are close, else returns None. Pure: no I/O.
    """
    name, edition = _split_edition(_norm(query))
    if not name:
        return None
    pool = [c for c in creatures if edition is None or c.edition == edition]
    candidates = [c for c in pool if _norm(c.name) == name]
    if not candidates:
        candidates = [c for c in pool if name in _norm(c.name)]
    if not candidates:
        _suggest(query, name, pool)
        return None
    if len({_norm(c.name) for c in candidates}) > 1:
        labels = sorted({c.name for c in candidates})[:_LIST_LIMIT]
        raise CreatureLookupError(
            f'"{query}" matches several monsters: {", ".join(labels)}. Use a more exact name.'
        )
    return min(candidates, key=lambda c: (c.edition != "5.5e", c.third_party, c.id))

def _norm(text: str) -> str:
    return re.sub(r"[\W_]+", " ", text.casefold()).strip()

def _split_edition(normalized: str) -> tuple[str, str | None]:
    """Drop a final 2014/2024 token when a name is left in front of it."""
    head, _, last = normalized.rpartition(" ")
    if head and last in _EDITION_TOKEN:
        return head, _EDITION_TOKEN[last]
    return normalized, None

def _suggest(query: str, name: str, pool: Sequence[Creature]) -> None:
    """Raise CreatureLookupError with close names; return quietly when nothing is close."""
    originals: dict[str, set[str]] = {}
    for creature in pool:
        originals.setdefault(_norm(creature.name), set()).add(creature.name)
    close = difflib.get_close_matches(
        name, sorted(originals), n=_SUGGEST_LIMIT, cutoff=_SUGGEST_CUTOFF
    )
    if not close:
        return
    labels = [min(originals[key]) for key in close]
    raise CreatureLookupError(f'No SRD monster named "{query}". Did you mean: {", ".join(labels)}?')
