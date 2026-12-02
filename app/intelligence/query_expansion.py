from collections.abc import Callable

from app.services.logger import get_logger

logger = get_logger(__name__)


def expand_query_for_5e(query: str, generate: Callable[[str], str]) -> list[str]:
    """Translate a player question into canonical D&D 5e terms."""
    prompt = f"""You are a D&D 5e rules parser.
The player asked: "{query}"

List 3 to 5 official D&D 5e mechanical terms, conditions, actions, or skills relevant to answering this.
Return ONLY a comma-separated list. No introductory text, no markdown, no explanations."""

    try:
        result_text = generate(prompt)
        expanded_terms = [
            term.strip().lower() for term in result_text.strip().split(",") if term.strip()
        ]
        logger.info("query_expansion.completed", extra={"term_count": len(expanded_terms)})
        return expanded_terms
    except Exception as exc:
        logger.warning("query_expansion.failed", extra={"error_type": type(exc).__name__})
        return []
