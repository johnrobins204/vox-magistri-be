from dataclasses import dataclass, field
from typing import Any


@dataclass(slots=True)
class ParameterSpec:
    name: str
    type: str
    description: str = ""
    required: bool = False
    minimum: int | float | None = None
    maximum: int | float | None = None
    enum: list[str] | None = None


@dataclass(slots=True)
class ToolSchema:
    name: str
    description: str
    parameters: list[ParameterSpec] = field(default_factory=list)