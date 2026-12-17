from collections.abc import Mapping

from app.constants import RULES
from app.intelligence.encounter_schema import EncounterSpec, parse_cr, project_level_cr
from app.intelligence.intent_models import IntentResult

REGIONS = frozenset(
    {
        "forest",
        "swamp",
        "desert",
        "mountain",
        "arctic",
        "coast",
        "ocean",
        "underground",
        "underdark",
        "urban",
        "plains",
        "grassland",
        "hills",
        "jungle",
        "feywild",
        "shadowfell",
        "wilderness",
    }
)
EDITIONS = frozenset({"2014", "2024"})


def build_search(intent: IntentResult | Mapping[str, object]) -> EncounterSpec:
    raw_level = _get(intent, "level")
    level = _parse_level(raw_level) if raw_level is not None else None
    difficulty = _normalize_difficulty(_get(intent, "difficulty"))

    generated_min, generated_max = project_level_cr(level, difficulty)
    cr_min = parse_cr(_get(intent, "cr_min"), "cr_min")
    cr_max = parse_cr(_get(intent, "cr_max"), "cr_max")
    if cr_min is None:
        cr_min = generated_min
    if cr_max is None:
        cr_max = generated_max

    if cr_min is not None and cr_max is not None and cr_min > cr_max:
        raise ValueError("cr_min cannot be greater than cr_max.")

    return EncounterSpec(
        level=level,
        region=_normalize_region(_get(intent, "region")),
        edition=_normalize_edition(_get(intent, "edition")),
        difficulty=difficulty,
        family=_optional_string(_get(intent, "family")),
        theme=_optional_string(_get(intent, "theme")),
        role=_optional_string(_get(intent, "role")),
        cr_min=cr_min,
        cr_max=cr_max,
    )


def _get(obj: IntentResult | Mapping[str, object], key: str) -> object:
    if isinstance(obj, Mapping):
        return obj.get(key)
    return getattr(obj, key, None)


def _parse_level(raw: object) -> int:
    try:
        level = int(raw)
    except (TypeError, ValueError):
        raise ValueError("Level must be numeric.") from None
    if not 1 <= level <= RULES.max_character_level:
        raise ValueError("Level must be between 1 and 20.")
    return level


def _normalize_region(raw: object) -> str | None:
    if not raw:
        return None
    region = str(raw).strip().lower()
    if region not in REGIONS:
        raise ValueError(f"Unknown region '{region}'.")
    return region


def _normalize_edition(raw: object) -> str | None:
    if not raw:
        return None
    edition = str(raw).strip()
    if edition not in EDITIONS:
        raise ValueError("Edition must be 2014 or 2024.")
    return edition


def _normalize_difficulty(raw: object) -> str | None:
    if raw is None:
        return None
    difficulty = str(raw).strip().lower()
    if difficulty not in {"easy", "normal", "hard", "deadly"}:
        raise ValueError(f"Unknown difficulty '{difficulty}'.")
    return difficulty


def _optional_string(raw: object) -> str | None:
    return None if raw is None else str(raw)
