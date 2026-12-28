"""Consolidated voice service: one place that turns parameters into a voice."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

from app.intelligence.voice_types import VoiceParams
from app.services.logger import get_logger

logger = get_logger(__name__)

VOICE_CONFIGS_PATH = Path(__file__).resolve().parent / "voice_configs" / "voice_configs.json"
DEFAULT_STYLE = "grounded"


@dataclass(frozen=True)
class Voice:
    prompt: str
    role: str
    style: str
    fmt: str | None
    forbidden: tuple[str, ...]

    def audit(self, text: str) -> list[str]:
        """Return every phrase in text that breaks this voice."""
        return [m.group(0) for p in self.forbidden for m in re.finditer(p, text)]


class VoiceService:
    def __init__(self, path: Path | str = VOICE_CONFIGS_PATH):
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        self._house = data["house"]
        self._roles = data["roles"]
        self._styles = data["styles"]
        self._formats = data["formats"]
        self._presets = data["presets"]
        for preset in self._presets.values():
            self._check(preset["role"], preset["style"], preset["format"])

    def options(self) -> dict[str, list[str]]:
        """Every name a caller may pass, e.g. to fill a settings menu."""
        return {
            "presets": list(self._presets),
            "roles": list(self._roles),
            "styles": list(self._styles),
            "formats": list(self._formats),
        }

    def get(
        self,
        preset: str | None = None,
        *,
        role: str | None = None,
        style: str | None = None,
        fmt: str | None = None,
        include_format: bool = True,
        strict_facts: bool = True,
    ) -> Voice:
        """Start from a preset or a role; any other argument overrides it."""
        if preset is not None and preset not in self._presets:
            raise ValueError(f"Unknown preset {preset!r}. Choose from: {', '.join(self._presets)}")
        base = self._presets[preset] if preset is not None else {}
        role = role or base.get("role")
        if role is None:
            raise ValueError("Pass a preset or a role")
        style = style or base.get("style", DEFAULT_STYLE)
        fmt = (fmt or base.get("format")) if include_format else None
        self._check(role, style, fmt)

        r, s = self._roles[role], self._styles[style]
        lines = [r["brief"], s["brief"]]
        forbidden = [rf"(?i)\b{re.escape(w)}\b" for w in self._house["avoid_words"]]
        forbidden += r.get("forbid_patterns", [])
        if fmt:
            lines.append(self._formats[fmt]["brief"])
        if strict_facts:
            lines += self._house["rules"]
        if not r["mechanics_allowed"]:
            lines.append(
                "Show abilities as things people can see, hear or feel, never as game numbers or rules terms."
            )
            forbidden += self._house["mechanics_patterns"]
        lines.append(
            f'Match the rhythm of this unrelated passage, not its content: "{s["sample"]}"'
        )
        return Voice("\n".join(lines), role, style, fmt, tuple(forbidden))

    def _check(self, role: str, style: str, fmt: str | None) -> None:
        for kind, name, table in (
            ("role", role, self._roles),
            ("style", style, self._styles),
            ("format", fmt, self._formats),
        ):
            if name is not None and name not in table:
                raise ValueError(f"Unknown {kind} {name!r}. Choose from: {', '.join(table)}")


@lru_cache(maxsize=1)
def get_voice_params() -> VoiceParams:
    return VoiceParams


def load_voice_configs(path: Path | str = VOICE_CONFIGS_PATH) -> dict[str, str]:
    """The name -> string mapping existing callers expect. Empty if loading fails."""
    try:
        service = VoiceService(path)
        return {
            name: service.get(name, include_format=False, strict_facts=False).prompt
            for name in service.options()["presets"]
        }
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        logger.warning("voice_configs.unavailable", extra={"path": str(path), "reason": str(error)})
        return {}
