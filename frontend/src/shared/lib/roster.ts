import {
  isCharacter,
  PLACEHOLDER_CHARACTER,
  normalizeCharacter,
  type Character,
} from './character'

// Roster persistence: all canonical characters plus the active character id.

const ROSTER_KEY = 'vox.characters'
const ACTIVE_KEY = 'vox.active_character'

export function loadRoster(): Character[] {
  try {
    const raw = localStorage.getItem(ROSTER_KEY)
    if (raw) {
      const parsed = JSON.parse(raw) as Character[]
      if (Array.isArray(parsed)) {
        return parsed.filter(isCharacter)
      }
    }
    return []
  } catch {
    return []
  }
}

export function saveRoster(roster: Character[]): void {
  localStorage.setItem(ROSTER_KEY, JSON.stringify(roster.filter(isCharacter)))
}

export function loadActiveId(): string | null {
  return localStorage.getItem(ACTIVE_KEY)
}

export function saveActiveId(id: string | null): void {
  if (id) {
    localStorage.setItem(ACTIVE_KEY, id)
  } else {
    localStorage.removeItem(ACTIVE_KEY)
  }
}

/** The hero shown on the rail: only an exact active-ID match, otherwise the placeholder. */
export function resolveActive(roster: Character[], activeId: string | null): Character {
  roster = roster.filter(isCharacter)
  const found = roster.find((c) => c.id === activeId)
  return found ?? PLACEHOLDER_CHARACTER
}

/** The hero to send on session create, or null for the placeholder (never sent). */
export function sendableHero(roster: Character[], activeId: string | null): Character | null {
  if (!activeId) return null
  roster = roster.filter(isCharacter)
  return roster.find((c) => c.id === activeId) ?? null
}

export function upsertCharacter(roster: Character[], character: Character): Character[] {
  if (!isCharacter(character)) return roster.filter(isCharacter)
  const normalized = normalizeCharacter(character)
  const canonicalRoster = roster.filter(isCharacter)
  const index = canonicalRoster.findIndex((c) => c.id === normalized.id)
  if (index === -1) {
    return [...canonicalRoster, normalized]
  }
  const clone = [...canonicalRoster]
  clone[index] = normalized
  return clone
}

export function removeCharacter(roster: Character[], id: string): Character[] {
  return roster.filter((c) => isCharacter(c) && c.id !== id)
}
