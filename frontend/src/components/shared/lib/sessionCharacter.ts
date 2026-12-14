import type { CharacterDocumentV1 } from './characterDocument'
import type { Character } from './character'

export function createSessionCharacterSnapshot(
  document: CharacterDocumentV1,
): Character {
  return document.character
}