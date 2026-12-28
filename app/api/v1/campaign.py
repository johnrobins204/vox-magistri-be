"""Campaign setup API actions (SPEC-0039 WP-2)."""

import asyncio

from fastapi import APIRouter, Depends, HTTPException

from app.constants import LIMITS
from app.deps import get_inference_service, get_world_store, require_local_token
from app.intelligence.prompts import build_campaign_prompt_suggestion_prompt
from app.schemas.v1 import (
    CampaignPromptSuggestionReq,
    CampaignPromptSuggestionResp,
)
from app.services.campaign_setup import resolve_campaign_entities
from app.type_defs import InferenceRole, WorldStore

router = APIRouter(
    prefix="/api/v1/campaigns",
    tags=["campaigns"],
    dependencies=[Depends(require_local_token)],
)


def _world_store(store: WorldStore | None = Depends(get_world_store)) -> WorldStore:
    if store is None:
        raise HTTPException(status_code=503, detail="World store unavailable")
    return store


@router.post("/prompt-suggestion", response_model=CampaignPromptSuggestionResp)
async def suggest_campaign_prompt(
    req: CampaignPromptSuggestionReq,
    store: WorldStore = Depends(_world_store),
    inference=Depends(get_inference_service),
):
    if inference is None or getattr(inference, "model_loaded", True) is False:
        raise HTTPException(status_code=503, detail="Inference service unavailable")

    try:
        entities = resolve_campaign_entities(store, req.selected_entity_ids)
    except (KeyError, ValueError) as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc

    character = req.character.model_dump(exclude_none=True) if req.character else None
    prompt = build_campaign_prompt_suggestion_prompt(req.brief, character, entities)
    try:
        result = await asyncio.to_thread(
            inference.generate,
            prompt,
            role=InferenceRole.NARRATION,
        )
    except Exception as exc:
        raise HTTPException(status_code=502, detail="Inference request failed") from exc

    if not isinstance(result, str):
        raise HTTPException(status_code=502, detail="Inference returned invalid output")
    result = result.strip()
    if not result or len(result) > LIMITS.campaign_brief_max_chars:
        raise HTTPException(status_code=502, detail="Inference returned invalid output")
    return CampaignPromptSuggestionResp(prompt=result)
