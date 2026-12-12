from __future__ import annotations

from app.config import get_settings
from app.intelligence.prompts import (
    NarratorVoiceParams,
)
from app.intelligence.prompts import (
    build_opening_narration_prompt as build_canonical_opening_prompt,
)


def build_opening_narration_prompt(
    character: dict,
    world_entities: list[dict],
    budget_chars: int = 800,
    campaign_prompt: str | None = None,
) -> str:
    prompts = get_settings().prompts
    params = NarratorVoiceParams(
        tone=prompts.dm_voice.tone,
        dm_persona=prompts.dm_voice.persona,
        verbosity=prompts.verbosity_default,
        sensory_focus=prompts.dm_voice.sensory_focus,
        consequence_level=prompts.dm_voice.consequence_level,
    )
    return build_canonical_opening_prompt(
        character,
        world_entities,
        params,
        budget_chars,
        campaign_prompt,
    )


__all__ = ["build_opening_narration_prompt"]
