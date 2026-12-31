import math
from dataclasses import dataclass

from app.intelligence.tools.tool_schema import ParameterSpec, ToolSchema

ENCOUNTER_FIELDS = frozenset(
    {
        "level",
        "region",
        "edition",
        "difficulty",
        "family",
        "theme",
        "role",
        "cr_min",
        "cr_max",
    }
)

LEVEL_CR_TABLE: dict[int, tuple[float, float]] = {
    1: (0.0, 1.0),
    2: (0.0, 1.0),
    3: (0.0, 2.0),
    4: (1.0, 3.0),
    5: (2.0, 4.0),
    6: (2.0, 5.0),
    7: (3.0, 6.0),
    8: (4.0, 7.0),
    9: (5.0, 8.0),
    10: (5.0, 10.0),
    11: (6.0, 11.0),
    12: (7.0, 12.0),
    13: (8.0, 13.0),
    14: (9.0, 14.0),
    15: (10.0, 15.0),
    16: (11.0, 16.0),
    17: (12.0, 18.0),
    18: (14.0, 20.0),
    19: (16.0, 22.0),
    20: (18.0, 30.0),
}

_FRACTION_MAP: dict[str, float] = {
    "0": 0.0,
    "1/8": 0.125,
    "1/4": 0.25,
    "1/2": 0.5,
}


@dataclass(frozen=True, slots=True)
class EncounterSpec:
    level: int | None = None
    region: str | None = None
    edition: str | None = None
    difficulty: str | None = None
    family: str | None = None
    theme: str | None = None
    role: str | None = None
    cr_min: float | None = None
    cr_max: float | None = None


def project_level_cr(
    level: int | None,
    difficulty: str | None,
) -> tuple[float | None, float | None]:
    if level is None:
        return None, None

    cr_min, cr_max = LEVEL_CR_TABLE[level]
    adjustment = {"easy": -2, "hard": 2, "deadly": 4}.get(difficulty, 0)
    return cr_min, max(cr_min, cr_max + adjustment)


def parse_cr(raw: object, label: str) -> float | None:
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
    if value is None or not math.isfinite(value) or value < 0:
        raise ValueError(f"{label} must be a non-negative number.")
    return value


TOOL_SCHEMA = ToolSchema(
    name="encounter",
    description="Generate a random encounter",
    parameters=[
        ParameterSpec(name="level", type="int", minimum=1, maximum=20),
        ParameterSpec(name="region", type="string"),
        ParameterSpec(name="edition", type="string", enum=["2014", "2024"]),
        ParameterSpec(
            name="difficulty",
            type="string",
            enum=["easy", "normal", "hard", "deadly"],
        ),
        ParameterSpec(name="family", type="string"),
        ParameterSpec(name="theme", type="string"),
        ParameterSpec(name="role", type="string"),
        ParameterSpec(name="cr_min", type="number", minimum=0),
        ParameterSpec(name="cr_max", type="number", minimum=0),
    ],
)
