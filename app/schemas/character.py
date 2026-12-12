from pydantic import BaseModel

from app.models.character.character import Character


class CharacterResp(Character):
    """Canonical backend character read representation."""


class CharacterListResp(BaseModel):
    characters: list[CharacterResp]
