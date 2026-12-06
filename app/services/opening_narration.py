from __future__ import annotations

import re

from app.config import get_settings
from app.intelligence.prompt_builders import (
    NarratorVoiceParams,
    build_narrator_prompt,
    build_world_section,
    select_world_entities,
)


def _query_tokens(texts: list[str]) -> set[str]:
    tokens: set[str] = set()
    for text in texts:
        tokens.update(
            token for token in re.findall(r"[a-z0-9]+", text.casefold()) if len(token) >= 3
        )
    return tokens


def build_opening_narration_prompt(
    character: dict,
    world_entities: list[dict],
    budget_chars: int = 800,
    campaign_prompt: str | None = None,
) -> str:
    character = character or {}
    texts = [
        str(character.get(field) or "")
        for field in ("name", "species", "lineage")
        if character.get(field)
    ]
    if campaign_prompt is not None:
        selected = []
        for entity in world_entities:
            if entity.get("status") != "canon":
                continue
            selected.append(entity)
            if len(build_world_section(selected)) > budget_chars:
                selected.pop()
                break
        world_section = build_world_section(selected)
    else:
        selected = select_world_entities(world_entities, texts, budget_chars)
        query = _query_tokens(texts)
        matched = []
        for entity in selected:
            name_alias_tokens = _query_tokens([str(entity.get("name") or "")])
            for alias in entity.get("aliases") or []:
                name_alias_tokens.update(_query_tokens([str(alias)]))
            if name_alias_tokens & query:
                matched.append(entity)
        world_section = build_world_section(matched)

    scenario_context = ""
    if campaign_prompt:
        scenario_context = f"SCENARIO CONTEXT:\n{campaign_prompt.strip()}\nEND SCENARIO CONTEXT\n"
    name = str(character.get("name") or "the hero")
    adjudicator_output = (
        f"{scenario_context}{world_section}\nThe adventure begins for {name}."
        if scenario_context or world_section
        else f"The adventure begins for {name}."
    )
    prompts = get_settings().prompts
    params = NarratorVoiceParams(
        tone=prompts.dm_voice.tone,
        dm_persona=prompts.dm_voice.persona,
        verbosity=prompts.verbosity_default,
        sensory_focus=prompts.dm_voice.sensory_focus,
        consequence_level=prompts.dm_voice.consequence_level,
    )
    return build_narrator_prompt(adjudicator_output, params, player_intent=None)


__all__ = ["build_opening_narration_prompt"]
