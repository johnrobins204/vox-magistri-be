from dataclasses import dataclass

from app.intelligence.tool_schema import (
    ParameterSpec,
    ToolSchema,
)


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


TOOL_SCHEMA = ToolSchema(
    name="encounter",
    description="Generate a random encounter",
    parameters=[
        ParameterSpec(
            name="level",
            type="int",
            minimum=1,
            maximum=20,
        ),
        ParameterSpec(
            name="region",
            type="string",
        ),
        ParameterSpec(
            name="difficulty",
            type="string",
        ),
        ParameterSpec(
            name="theme",
            type="string",
        ),
        ParameterSpec(
            name="family",
            type="string",
        ),
        ParameterSpec(
            name="role",
            type="string",
        ),
    ],
)
