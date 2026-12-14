from collections.abc import Callable

from app.intelligence.prompts import build_query_expansion_prompt
from app.services.logger import get_logger

logger = get_logger(__name__)


def expand_query_for_5e(query: str, generate: Callable[[str], str]) -> list[str]:
    """Translate a player question into canonical D&D 5e terms."""
    prompt = build_query_expansion_prompt(query)

    try:
        result_text = generate(prompt)
        expanded_terms = [
            term.strip().lower() for term in result_text.strip().split(",") if term.strip()
        ]
        logger.info("query_expansion.completed", extra={"term_count": len(expanded_terms)})
        return expanded_terms
    except Exception as exc:  # noqa: BLE001  # Expansion is an optional fail-soft enhancement.
        logger.warning("query_expansion.failed", extra={"error_type": type(exc).__name__})
        return []
