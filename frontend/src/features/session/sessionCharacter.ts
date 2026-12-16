import type { CharacterDocumentV1 } from "../../shared/lib/characterDocument";
import type { Character } from "../../shared/lib/character";

export function createSessionCharacterSnapshot(
  document: CharacterDocumentV1,
): Character {
  return document.character;
}
