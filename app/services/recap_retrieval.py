"""Choose recap exchanges by relevance to the current action, then by recency."""

from __future__ import annotations

from collections.abc import Callable

from app.intelligence.embeddings import cosine_similarity
from app.intelligence.prompts import pack_recap_turns
from app.services.logger import get_logger

logger = get_logger("app.services.recap_retrieval")

MAX_RELEVANT = 2
MAX_CACHE = 5000
_cache: dict[str, list[float]] = {}


def _vector(text: str, embed: Callable[[str], list[float]]) -> list[float]:
    if text not in _cache:
        if len(_cache) >= MAX_CACHE:
            _cache.clear()
        _cache[text] = embed(text)
    return _cache[text]


def retrieve_recap_turns(turns, query: str, budget_chars: int, embed):
    """Return the subset of turns to recap, in story order; on failure return all."""
    if embed is None or not query.strip() or pack_recap_turns(turns, budget_chars)[1] == len(turns):
        return turns
    usable = [i for i, turn in enumerate(turns) if pack_recap_turns([turn], budget_chars)[1]]
    try:
        target = _vector(f"search_query: {query}", embed)
        scores = {
            i: cosine_similarity(
                target,
                _vector(
                    "search_document: " + "\n".join(str(m.get("content") or "") for m in turns[i]),
                    embed,
                ),
            )
            for i in usable
        }
    except Exception as exc:  # noqa: BLE001  # Retrieval is optional; keep the plain recap.
        logger.warning("recap.retrieval_failed", extra={"error_type": type(exc).__name__})
        return turns
    relevant = sorted(usable, key=lambda i: (scores[i], i), reverse=True)[:MAX_RELEVANT]
    chosen: list[int] = []
    for i in [*relevant[:1], *usable[-1:], *relevant[1:], *reversed(usable)]:
        if i in chosen:
            continue
        trial = sorted([*chosen, i])
        if pack_recap_turns([turns[j] for j in trial], budget_chars)[1] == len(trial):
            chosen = trial
    return [turns[i] for i in chosen]
