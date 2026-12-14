import { isCharacter, type Character } from './character'

export interface CharacterRevision {
  revision: number
  createdAt: string
  modifiedAt: string
}

export interface CharacterDocumentV1 {
  format: 'vox-character'
  formatVersion: 1

  characterId: string

  revision: CharacterRevision

  character: Character

  extensions?: Record<string, unknown>
}

export interface CharacterLibraryEntry {
  characterId: string
  name: string
  lineage: string
  level: number
  charClass: string
  modifiedAt: string
  storageRef: string
}

export interface ParseResult {
  document: CharacterDocumentV1
}

export class CharacterDocumentError extends Error {}

export class UnsupportedVersionError extends CharacterDocumentError {}

export class InvalidDocumentError extends CharacterDocumentError {}

function isObject(value: unknown): value is Record<string, unknown> {
  return typeof value === 'object' && value !== null
}

export function isCharacterDocumentV1(
  value: unknown,
): value is CharacterDocumentV1 {
  if (!isObject(value)) return false

  if (value.format !== 'vox-character') return false
  if (value.formatVersion !== 1) return false

  if (typeof value.characterId !== 'string') return false
  if (!isObject(value.revision)) return false
  if (typeof value.revision.revision !== 'number') return false
  if (typeof value.revision.createdAt !== 'string') return false
  if (typeof value.revision.modifiedAt !== 'string') return false
  if (value.extensions !== undefined && !isObject(value.extensions)) return false
  if (!isCharacter(value.character)) return false
  return value.characterId === value.character.id
}

export function createCharacterDocument(
  character: Character,
): CharacterDocumentV1 {
  const now = new Date().toISOString()

  return {
    format: 'vox-character',
    formatVersion: 1,
    characterId: character.id,
    revision: {
      revision: 1,
      createdAt: now,
      modifiedAt: now,
    },
    character,
  }
}

export function reviseCharacterDocument(
  existing: CharacterDocumentV1,
  nextCharacter: Character,
): CharacterDocumentV1 {
  return {
    ...existing,
    character: nextCharacter,
    revision: {
      ...existing.revision,
      revision: existing.revision.revision + 1,
      modifiedAt: new Date().toISOString(),
    },
  }
}

export function serializeCharacterDocument(
  document: CharacterDocumentV1,
): string {
  return JSON.stringify(document, null, 2)
}

export function parseCharacterDocumentJson(
  text: string,
): CharacterDocumentV1 {
  let raw: unknown

  try {
    raw = JSON.parse(text)
  } catch {
    throw new InvalidDocumentError('Invalid JSON')
  }

  if (!isObject(raw)) {
    throw new InvalidDocumentError('Document must be an object')
  }

  if (raw.format !== 'vox-character') {
    throw new InvalidDocumentError('Unknown format')
  }

  if (raw.formatVersion !== 1) {
    throw new UnsupportedVersionError(
      `Unsupported format version: ${String(raw.formatVersion)}`,
    )
  }

  if (!isCharacterDocumentV1(raw)) {
    throw new InvalidDocumentError('Document validation failed')
  }

  return raw
}

export function toLibraryEntry(
  document: CharacterDocumentV1,
  storageRef: string,
): CharacterLibraryEntry {
  return {
    characterId: document.characterId,
    name: document.character.identity.name,
    lineage: document.character.identity.species_slug,
    level: document.character.progression.classes.reduce(
      (total, entry) => total + entry.level,
      0,
    ) || 1,
    charClass: document.character.progression.classes[0]?.class_slug ?? '',
    modifiedAt: document.revision.modifiedAt,
    storageRef,
  }
}