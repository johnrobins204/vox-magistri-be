from collections.abc import Mapping

from app.intelligence.encounter_schema import EncounterSpec
from app.intelligence.intent_models import IntentResult

_FRACTION_MAP: dict[str, float] = {
    "0": 0.0,
    "1/8": 0.125,
    "1/4": 0.25,
    "1/2": 0.5,
}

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
    level = _parse_level(raw_level) if raw_level is not None else 1
    difficulty = _get(intent, "difficulty")

    cr_min = _parse_cr(_get(intent, "cr_min"), "cr_min")
    cr_max = _parse_cr(_get(intent, "cr_max"), "cr_max")
    if cr_min is None:
        cr_min = max(0, level - 2)
    if cr_max is None:
        cr_max = level + 1
        if difficulty == "easy":
            cr_max -= 2
        elif difficulty == "hard":
            cr_max += 2
        elif difficulty == "deadly":
            cr_max += 4

    if cr_min > cr_max:
        raise ValueError("cr_min cannot be greater than cr_max.")

    return EncounterSpec(
        level=level,
        region=_normalize_region(_get(intent, "region")),
        edition=_normalize_edition(_get(intent, "edition")),
        difficulty=difficulty,
        family=_get(intent, "family"),
        theme=_get(intent, "theme"),
        role=_get(intent, "role"),
        cr_min=float(cr_min),
        cr_max=float(cr_max),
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
    if not 1 <= level <= 20:
        raise ValueError("Level must be between 1 and 20.")
    return level


def _parse_cr(raw: object, label: str) -> float | None:
    if raw is None:
        return None
    if isinstance(raw, int | float):
        value = float(raw)
    else:
        cleaned = str(raw).strip()
        value = _FRACTION_MAP.get(cleaned)
        if value is None:
            try:
                value = float(cleaned)
            except ValueError:
                value = None
    if value is None or value < 0:
        raise ValueError(f"{label} must be a non-negative number.")
    return value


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
