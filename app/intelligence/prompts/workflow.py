from __future__ import annotations

import json
import re
from collections.abc import Mapping, Sequence

from app.constants import BUDGETS
from app.intelligence.voice_configs.voice_types import VoiceParams
from app.models.character.character import Character

from .chat import build_world_section, select_world_entities
from .one_shot import build_narrator_prompt


def _query_tokens(texts: list[str]) -> set[str]:
    tokens: set[str] = set()
    for text in texts:
        tokens.update(
            token
            for token in re.findall(r"[a-z0-9]+", text.casefold())
            if len(token) >= BUDGETS.min_keyword_token_len
        )
    return tokens


def build_opening_narration_prompt(
    character: Character | Mapping[str, object] | None,
    world_entities: Sequence[dict[str, object]],
    voice: VoiceParams,
    budget_chars: int = 800,
    campaign_prompt: str | None = None,
) -> str:
    """Build opening narration from explicit character, world and voice inputs."""
    typed = Character.model_validate(character) if character is not None else None
    texts = (
        [
            value
            for value in (
                typed.identity.name,
                typed.identity.species_slug,
                typed.identity.subspecies_slug,
            )
            if value
        ]
        if typed is not None
        else []
    )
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
    name = typed.identity.name if typed is not None else "the hero"
    adjudicator_output = (
        f"{scenario_context}{world_section}\nThe adventure begins for {name}."
        if scenario_context or world_section
        else f"The adventure begins for {name}."
    )
    return build_narrator_prompt(adjudicator_output, voice, player_intent=None)


def build_query_expansion_prompt(query: str) -> str:
    """Build the one-shot rules query-expansion prompt."""
    return f"""You are a D&D 5e rules parser.
The player asked: "{query}"

List 3 to 5 official D&D 5e mechanical terms, conditions, actions, or skills relevant to answering this.
Return ONLY a comma-separated list. No introductory text, no markdown, no explanations."""


def build_turn_plan_prompt(
    intent: str,
    lookup_text: str,
    *,
    max_intent_chars: int = 4000,
    max_lookup_chars: int = 2000,
) -> str:
    """Build the bounded child turn-planning prompt."""
    payload: dict[str, object] = {
        "intent": intent[:max_intent_chars],
        "ruleset": "5.5e",
        "task": "Return exactly one fenced JSON object for TurnPlanProposal.",
        "plan_shape": {
            "actor_id": "player",
            "ruleset": "5.5e",
            "steps": [
                "move|action|bonus|reaction|check|save|cast|resource|end-turn",
            ],
        },
    }
    if lookup_text:
        payload["rules_lookup"] = lookup_text[:max_lookup_chars]
    return (
        "Create a bounded child turn plan. Do not compute costs, rolls, resource balances, "
        "or effects. Use only the accepted step kinds and 5.5e ruleset. Rules lookup text is "
        "read-only context.\n" + json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
    )
