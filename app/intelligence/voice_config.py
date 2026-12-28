"""Voice service: takes enums, reads the JSON library, returns VoiceParams."""

from __future__ import annotations

import json
import re
from functools import lru_cache
from pathlib import Path
from typing import Any

from app.intelligence.voice_types import (
    VoiceFormat,
    VoiceParams,
    VoicePreset,
    VoiceRole,
    VoiceStyle,
)
from app.services.logger import get_logger

logger = get_logger(__name__)

VOICE_CONFIGS_PATH = Path(__file__).resolve().parent / "voice_configs" / "voice_configs.json"


class VoiceService:
    def __init__(self, path: Path | str = VOICE_CONFIGS_PATH):
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        self._house = data["house"]
        self._roles = data["roles"]
        self._styles = data["styles"]
        self._formats = data["formats"]
        self._presets = data["presets"]

    def options(self) -> dict[str, list[str]]:
        return {
            "presets": list(self._presets),
            "roles": list(self._roles),
            "styles": list(self._styles),
            "formats": list(self._formats),
        }

    def compose(
        self,
        preset: VoicePreset | None = None,
        *,
        role: VoiceRole | None = None,
        style: VoiceStyle | None = None,
        fmt: VoiceFormat | None = None,
        include_format: bool = True,
        strict_facts: bool = True,
    ) -> dict[str, Any]:
        """The library half of VoiceParams. Needs no app settings."""
        base = self._lookup(self._presets, "preset", preset) if preset else {}
        role = role or base.get("role")
        if role is None:
            raise ValueError("Pass a preset or a role")
        style = style or base.get("style", VoiceStyle.GROUNDED)
        fmt = (fmt or base.get("format")) if include_format else None

        r = self._lookup(self._roles, "role", role)
        s = self._lookup(self._styles, "style", style)
        lines = [r["brief"], s["brief"]]
        forbidden = [rf"(?i)\b{re.escape(w)}\b" for w in self._house["avoid_words"]]
        forbidden += r.get("forbid_patterns", [])
        if fmt:
            lines.append(self._lookup(self._formats, "format", fmt)["brief"])
        if strict_facts:
            lines += self._house["rules"]
        if not r["mechanics_allowed"]:
            lines.append(
                "Show abilities as things people can see, hear or feel, "
                "never as game numbers or rules terms."
            )
            forbidden += self._house["mechanics_patterns"]
        lines.append(
            f'Match the rhythm of this unrelated passage, not its content: "{s["sample"]}"'
        )
        return {
            "voice_prompt": "\n".join(lines),
            "role": role,
            "style": style,
            "fmt": fmt,
            "forbidden": tuple(forbidden),
        }

    def get(self, preset: VoicePreset | None = None, **choices: Any) -> VoiceParams:
        from app.config import get_settings  # imported here to avoid an import cycle

        p = get_settings().prompts
        return VoiceParams(
            tone=p.dm_voice.tone,
            dm_persona=p.dm_voice.persona,
            verbosity=p.verbosity_default,
            sensory_focus=p.dm_voice.sensory_focus,
            consequence_level=p.dm_voice.consequence_level,
            **self.compose(preset, **choices),
        )

    @staticmethod
    def _lookup(table: dict[str, Any], kind: str, name: str) -> Any:
        if name not in table:
            raise ValueError(f"Unknown {kind} {name!r}. Choose from: {', '.join(table)}")
        return table[name]


@lru_cache(maxsize=1)
def get_voice_service() -> VoiceService:
    return VoiceService()


def get_voice_params(
    preset: VoicePreset | None = None,
    *,
    role: VoiceRole | None = None,
    style: VoiceStyle | None = None,
    fmt: VoiceFormat | None = None,
    include_format: bool = True,
    strict_facts: bool = True,
) -> VoiceParams:
    """The one function the app calls."""
    return get_voice_service().get(
        preset,
        role=role,
        style=style,
        fmt=fmt,
        include_format=include_format,
        strict_facts=strict_facts,
    )


def load_voice_configs(path: Path | str = VOICE_CONFIGS_PATH) -> dict[str, str]:
    """The name -> string mapping existing callers expect. Empty if loading fails."""
    try:
        service = VoiceService(path)
        return {
            preset.value: service.compose(preset, include_format=False, strict_facts=False)[
                "voice_prompt"
            ]
            for preset in VoicePreset
        }
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        logger.warning("voice_configs.unavailable", extra={"path": str(path), "reason": str(error)})
        return {}
