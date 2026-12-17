from typing import Any

from app.constants import LIMITS


def normalize_conditions(value: Any) -> list[str]:
    """Normalize user-facing condition labels consistently."""
    if value is None:
        return []
    if isinstance(value, str) or not isinstance(value, list | tuple | set):
        raise ValueError("conditions must be a list of strings")
    seen: set[str] = set()
    cleaned: list[str] = []
    for item in value:
        if not isinstance(item, str):
            raise ValueError("conditions must contain only strings")
        text = item.strip()
        if len(text) > LIMITS.condition_label_max_len:
            raise ValueError("conditions cannot exceed 40 characters")
        if not text:
            continue
        key = text.casefold()
        if key not in seen:
            seen.add(key)
            cleaned.append(text)
    return cleaned
