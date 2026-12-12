from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException

from app.deps import get_session_store, require_local_token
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


@router.get("/{character_id}", response_model=CharacterResp)
async def get_character(character_id: str, store: Store):
    try:
        return CharacterResp.model_validate(store.get_character_by_id(character_id))
    except KeyError:
        raise HTTPException(status_code=404, detail="Character not found") from None
