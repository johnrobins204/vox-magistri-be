from app.intelligence.encounter_schema import parse_cr
from app.intelligence.intent_models import IntentResult
from app.intelligence.sanitizers import (
    normalize_difficulty,
    normalize_level,
    normalize_region,
)


def normalize_intent(
    tool_name: str,
    extracted: dict[str, object],
) -> IntentResult:

    return IntentResult(
        tool=tool_name,
        level=normalize_level(extracted.get("level")),
        region=normalize_region(extracted.get("region")),
        edition=_normalize_edition(extracted.get("edition")),
        difficulty=normalize_difficulty(extracted.get("difficulty")),
        family=extracted.get("family"),
        theme=extracted.get("theme"),
        role=extracted.get("role"),
        cr_min=parse_cr(extracted.get("cr_min"), "cr_min"),
        cr_max=parse_cr(extracted.get("cr_max"), "cr_max"),
        confidence=float(
            extracted.get(
                "confidence",
                0.0,
            )
        ),
    )


def _normalize_edition(raw: object) -> str | None:
    if raw is None:
        return None
    edition = str(raw).strip().lower()
    return {
        "2014": "2014",
        "5e": "2014",
        "2024": "2024",
        "5.5e": "2024",
    }.get(edition, edition)
