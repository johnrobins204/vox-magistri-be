"""Prompt and context assembly for OllamaInferenceService chat jobs."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

from app.intelligence.prompts import (
    build_final_chat_messages,
    pack_recap_turns,
    select_recap_turns,
    select_world_entities,
)
from app.models.character.character import Character
from app.reference.species import Species
from app.services.inference_events import InferenceJob
from app.services.logger import get_logger
from app.services.recap_retrieval import retrieve_recap_turns

logger = get_logger("app.services.inference_service")


@dataclass(frozen=True)
class PromptBuilderConfig:
    """Read-only configuration extracted from OllamaInferenceService."""

    system_prompt: str
    sidechat_prompt: str
    recap_budget_chars: int
    max_turns: int
    max_field_len: int
    species_by_id: dict[str, Species]
    world_store: Any | None
    world_budget: int
    embed: Callable[[str], list[float]] | None = None


@dataclass(frozen=True)
class _WorldInjectionContext:
    job: InferenceJob
    system: str
    history: list[dict[str, Any]]
    current_text: str
    assembly: dict[str, Any]
    narrate: bool
    campaign_prompt: str | None


def build_chat_job_messages(
    job: InferenceJob,
    dispatch: Any,
    config: PromptBuilderConfig,
) -> tuple[list[dict[str, str]], bool]:
    """Build the final chat message list (including optional recap and world context)."""
    history = job.store.list_messages(job.session_id)
    current = job.store.get_message(job.session_id, job.message_id)
    raw_character = job.store.get_character(job.session_id)
    character = Character.model_validate(raw_character) if raw_character is not None else None
    encounter = job.store.get_encounter(job.session_id)
    current_text = dispatch.args.strip() if dispatch.narrate else job.prompt
    campaign_prompt = _campaign_context(job) if dispatch.narrate else None
    recap_turns, recap_pairs, recap_chars = _recap_context(
        job, history, current, dispatch.narrate, config
    )
    if recap_turns:
        recap_turns = retrieve_recap_turns(
            recap_turns, current_text, config.recap_budget_chars, config.embed
        )
        recap, recap_pairs = pack_recap_turns(recap_turns, config.recap_budget_chars)
        recap_chars = len(recap)
    species_name, species_implications, species_resolved = _species_context(
        character, config.species_by_id
    )
    narrative_only = bool(current and (current.get("meta") or {}).get("narrative_only") is True)
    assembly = {
        "campaign_prompt": campaign_prompt,
        "recap_turns": recap_turns,
        "recap_budget_chars": config.recap_budget_chars,
        "encounter": encounter,
        "character": character,
        "species_name": species_name,
        "species_implications": species_implications,
        "max_turns": config.max_turns,
        "max_field_len": config.max_field_len,
        "narrative_only": narrative_only,
    }
    system = config.system_prompt if dispatch.narrate else config.sidechat_prompt
    messages = build_final_chat_messages(system, history, job.message_id, current_text, **assembly)
    messages = _inject_world_context(
        messages,
        _WorldInjectionContext(
            job=job,
            system=system,
            history=history,
            current_text=current_text,
            assembly=assembly,
            narrate=dispatch.narrate,
            campaign_prompt=campaign_prompt,
        ),
        config,
    )
    logger.info(
        "prompt.built",
        extra={
            "session_id": job.session_id,
            "message_id": job.message_id,
            "history_count": len(messages) - 2,
            "message_count": len(messages),
            "character": character is not None,
            "species_resolved": species_resolved,
            "recap_pairs": recap_pairs,
            "recap_chars": recap_chars,
            "encounter_participants": len(
                encounter.get("participants", [])
                if encounter and encounter.get("active") is True
                else []
            ),
        },
    )
    return messages, dispatch.narrate


def _campaign_context(job: InferenceJob) -> str | None:
    try:
        setup = job.store.get_campaign_setup(job.session_id)
        return setup["prompt"] if setup is not None else None
    except Exception:  # noqa: BLE001  # Campaign context is optional prompt input.
        logger.warning(
            "campaign_setup.unavailable",
            extra={"session_id": job.session_id, "message_id": job.message_id},
        )
        return None


def _recap_context(
    job: InferenceJob,
    history: list[dict[str, Any]],
    current: dict[str, Any] | None,
    narrate: bool,
    config: PromptBuilderConfig,
) -> tuple[list[Any], int, int]:
    if not narrate or config.recap_budget_chars <= 0:
        return [], 0, 0
    turns = select_recap_turns(
        history,
        job.message_id,
        max_turns=config.max_turns,
        narrative_only=bool(current and (current.get("meta") or {}).get("narrative_only") is True),
    )
    recap, pairs = pack_recap_turns(turns, config.recap_budget_chars)
    return turns, pairs, len(recap)


def _species_context(
    character: Character | None, species_by_id: dict[str, Species]
) -> tuple[str | None, str | None, bool]:
    species = species_by_id.get(character.identity.species_slug) if character is not None else None
    if species is None:
        return None, None, False
    return species.name, species.character_creation_implications, True


def _inject_world_context(
    messages: list[dict[str, str]],
    ctx: _WorldInjectionContext,
    config: PromptBuilderConfig,
) -> list[dict[str, str]]:
    if config.world_store is None or config.world_budget <= 0:
        return messages
    try:
        entities = config.world_store.list_entities(ctx.job.session_id)
    except Exception:  # noqa: BLE001  # World guidance is optional prompt input.
        logger.warning(
            "world.unavailable",
            extra={"session_id": ctx.job.session_id, "message_id": ctx.job.message_id},
        )
        entities = []
    query_texts = [message["content"] for message in messages[1:]]
    if ctx.campaign_prompt and ctx.narrate:
        query_texts.append(ctx.campaign_prompt)
    selected = select_world_entities(entities, query_texts, config.world_budget)
    if not selected:
        return messages
    messages = build_final_chat_messages(
        ctx.system,
        ctx.history,
        ctx.job.message_id,
        ctx.current_text,
        selected_world_entities=selected,
        **ctx.assembly,
    )
    logger.info(
        "world.injected",
        extra={
            "session_id": ctx.job.session_id,
            "message_id": ctx.job.message_id,
            "candidates": len(entities),
            "selected": len(selected),
        },
    )
    return messages
