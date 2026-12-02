from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Response, status

from app.deps import get_encounter_service, require_local_token
from app.schemas.v1 import (
    EncounterCreateReq,
    EncounterParticipantIn,
    EncounterParticipantUpdateReq,
    EncounterResp,
)
from app.services.encounter_service import EncounterError, EncounterService

router = APIRouter(
    prefix="/api/v1/sessions/{session_id}/encounter",
    tags=["encounter"],
    dependencies=[Depends(require_local_token)],
)


def _encounter_service(
    service: Annotated[EncounterService | None, Depends(get_encounter_service)],
) -> EncounterService:
    if service is None:
        raise HTTPException(status_code=503, detail="Encounter service unavailable")
    return service


Service = Annotated[EncounterService, Depends(_encounter_service)]


def _raise_service_error(error: EncounterError) -> None:
    raise HTTPException(status_code=error.status_code, detail=error.detail) from error


@router.post("", response_model=EncounterResp, status_code=status.HTTP_201_CREATED)
async def start_encounter(
    session_id: str,
    req: EncounterCreateReq,
    service: Service,
):
    try:
        return service.start(
            session_id,
            [participant.model_dump(mode="json") for participant in req.participants],
        )
    except EncounterError as exc:
        _raise_service_error(exc)


@router.get("", response_model=EncounterResp)
async def get_encounter(session_id: str, service: Service):
    try:
        return service.get(session_id)
    except EncounterError as exc:
        _raise_service_error(exc)


@router.post("/participants", response_model=EncounterResp)
async def add_participant(
    session_id: str,
    req: EncounterParticipantIn,
    service: Service,
):
    try:
        return service.add_participant(session_id, req.model_dump(mode="json"))
    except EncounterError as exc:
        _raise_service_error(exc)


@router.patch(
    "/participants/{participant_id}",
    response_model=EncounterResp,
)
async def update_participant(
    session_id: str,
    participant_id: str,
    req: EncounterParticipantUpdateReq,
    service: Service,
):
    if not req.model_fields_set:
        try:
            return service.get(session_id)
        except EncounterError as exc:
            _raise_service_error(exc)
    try:
        return service.update_participant(
            session_id,
            participant_id,
            **req.model_dump(exclude_unset=True),
        )
    except EncounterError as exc:
        _raise_service_error(exc)


@router.delete(
    "/participants/{participant_id}",
    response_model=EncounterResp | None,
)
async def remove_participant(
    session_id: str,
    participant_id: str,
    service: Service,
):
    try:
        return service.remove_participant(session_id, participant_id)
    except EncounterError as exc:
        _raise_service_error(exc)


@router.post("/advance", response_model=EncounterResp)
async def advance_encounter(session_id: str, service: Service):
    try:
        return service.advance(session_id)
    except EncounterError as exc:
        _raise_service_error(exc)


@router.delete("", status_code=status.HTTP_204_NO_CONTENT)
async def end_encounter(session_id: str, service: Service):
    try:
        service.end(session_id)
    except EncounterError as exc:
        _raise_service_error(exc)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
