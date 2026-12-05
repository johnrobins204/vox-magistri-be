from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, status

from app.deps import get_mutation_service, require_local_token
from app.schemas.mutations import (
    CharacterMutation,
    CharacterMutationResult,
    MutationAuditList,
)
from app.services.game_mutation_service import GameMutationService, MutationError

router = APIRouter(
    prefix="/api/v1/sessions/{session_id}",
    tags=["mutations"],
    dependencies=[Depends(require_local_token)],
)


def _mutation_service(
    service: Annotated[GameMutationService | None, Depends(get_mutation_service)],
) -> GameMutationService:
    if service is None:
        raise HTTPException(status_code=503, detail="Mutation service unavailable")
    return service


MutationService = Annotated[GameMutationService, Depends(_mutation_service)]


def _raise_service_error(error: MutationError) -> None:
    raise HTTPException(status_code=error.status_code, detail=error.detail) from error


@router.post(
    "/mutations",
    response_model=CharacterMutationResult,
    status_code=status.HTTP_200_OK,
)
async def mutate_character(
    session_id: str,
    command: CharacterMutation,
    service: MutationService,
):
    try:
        return service.mutate(session_id, command)
    except MutationError as exc:
        _raise_service_error(exc)


@router.get("/mutations", response_model=MutationAuditList)
async def list_mutation_audit(
    session_id: str,
    service: MutationService,
    limit: Annotated[int, Query(ge=1, le=1000)] = 100,
):
    try:
        return {"audits": service.list_audit(session_id, limit)}
    except MutationError as exc:
        _raise_service_error(exc)
