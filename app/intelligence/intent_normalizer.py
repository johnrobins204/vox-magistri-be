from app.intelligence.intent_models import IntentResult
from app.intelligence.sanitizers import (
    normalize_difficulty,
    normalize_level,
    normalize_region,
)


def normalize_intent(
    tool_name: str,
    extracted: dict,
):

    return IntentResult(
        tool=tool_name,
        level=normalize_level(
            extracted.get("level")
        ),
        region=normalize_region(
            extracted.get("region")
        ),
        difficulty=normalize_difficulty(
            extracted.get("difficulty")
        ),
        family=extracted.get("family"),
        theme=extracted.get("theme"),
        role=extracted.get("role"),
        confidence=float(
            extracted.get(
                "confidence",
                0.0,
            )
        ),
    )