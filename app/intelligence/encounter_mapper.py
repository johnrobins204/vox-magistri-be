from dataclasses import dataclass


@dataclass(slots=True)
class EncounterSearch:

    cr_min: float
    cr_max: float

    region: str | None = None
    family: str | None = None
    theme: str | None = None


def build_search(intent):

    level = getattr(intent, "level", None) or 1

    difficulty = getattr(intent, "difficulty", None)
    region = getattr(intent, "region", None)
    family = getattr(intent, "family", None)
    theme = getattr(intent, "theme", None)

    cr_min = max(
        0,
        level - 2,
    )

    cr_max = level + 1

    if difficulty == "easy":
        cr_max -= 2

    elif difficulty == "hard":
        cr_max += 2

    elif difficulty == "deadly":
        cr_max += 4

    return EncounterSearch(
        cr_min=cr_min,
        cr_max=cr_max,
        region=region,
        family=family,
        theme=theme,
    )
