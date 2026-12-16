from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Response, status

from app.deps import get_session_store, require_local_token
from app.models.character.character import Character
from app.schemas.character import CharacterListResp, CharacterResp
from app.type_defs import SessionStore

router = APIRouter(
    prefix="/api/v1/characters",
    tags=["characters"],
    dependencies=[Depends(require_local_token)],
)


def _session_store(
    store: Annotated[SessionStore | None, Depends(get_session_store)],
) -> SessionStore:
    if store is None:
        raise HTTPException(status_code=503, detail="Session store unavailable")
    return store


Store = Annotated[SessionStore, Depends(_session_store)]


@router.get("", response_model=CharacterListResp)
async def list_characters(store: Store):
    return CharacterListResp(characters=store.list_characters())


@router.post("", response_model=CharacterResp, status_code=status.HTTP_201_CREATED)
async def create_character(character: Character, store: Store):
    try:
        created = store.create_character(character.model_dump(mode="json"))
        return CharacterResp.model_validate(created)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(exc)) from None


@router.get("/{character_id}", response_model=CharacterResp)
async def get_character(character_id: str, store: Store):
    try:
        return CharacterResp.model_validate(store.get_character_by_id(character_id))
    except KeyError:
        raise HTTPException(status_code=404, detail="Character not found") from None


@router.put("/{character_id}", response_model=CharacterResp)
async def update_character(character_id: str, character: Character, store: Store):
    try:
        updated = store.update_character(character_id, character.model_dump(mode="json"))
        return CharacterResp.model_validate(updated)
    except KeyError:
        raise HTTPException(status_code=404, detail="Character not found") from None
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=str(exc)) from None


@router.delete("/{character_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_character(character_id: str, store: Store):
    try:
        store.delete_character(character_id)
    except KeyError:
        raise HTTPException(status_code=404, detail="Character not found") from None
    return Response(status_code=status.HTTP_204_NO_CONTENT)
