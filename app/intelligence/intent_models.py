from dataclasses import dataclass, field


@dataclass(slots=True)
class IntentResult:
    tool: str

    level: int | None = None
    region: str | None = None
    edition: str | None = None
    difficulty: str | None = None

    family: str | None = None
    theme: str | None = None
    role: str | None = None
    cr_min: float | None = None
    cr_max: float | None = None

    tags: list[str] = field(default_factory=list)

    confidence: float = 0.0
