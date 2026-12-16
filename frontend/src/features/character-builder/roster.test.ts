// @vitest-environment jsdom
import { beforeEach, describe, expect, it } from 'vitest'

import { newCharacter } from './character'
import {
  loadActiveId,
  loadRoster,
  resolveActive,
  saveRoster,
  sendableHero,
  upsertCharacter,
} from './roster'

const character = () => ({
  ...newCharacter(),
  id: 'hero-1',
  identity: {
    ...newCharacter().identity,
    name: 'Mira',
    species_slug: 'elf',
  },
})

beforeEach(() => {
  localStorage.clear()
})

describe('canonical roster storage', () => {
  it('round-trips valid canonical records unchanged', () => {
    const hero = character()
    saveRoster([hero])

    expect(loadRoster()).toEqual([hero])
  })

  it('does not persist non-canonical records passed through an untyped boundary', () => {
    const hero = character()
    saveRoster([hero, { id: 'flat', name: 'Flat Hero' } as never])

    expect(loadRoster()).toEqual([hero])
  })

  it('ignores flat and malformed entries while retaining valid canonical records', () => {
    const hero = character()
    localStorage.setItem(
      'vox.characters',
      JSON.stringify([
        hero,
        { id: 'flat', name: 'Flat Hero', abilities: { STR: 10 } },
        null,
        { ...hero, id: 'broken', identity: { name: 'Incomplete' } },
      ]),
    )

    expect(loadRoster()).toEqual([hero])
    localStorage.setItem('vox.characters', '{malformed')
    expect(loadRoster()).toEqual([])
  })

  it('does not read, migrate, or create the obsolete single-character path', () => {
    localStorage.setItem(
      'vox.character',
      JSON.stringify({ id: 'legacy', name: 'Old Hero', abilities: {} }),
    )

    expect(loadRoster()).toEqual([])
    expect(localStorage.getItem('vox.character')).not.toBeNull()
    expect(localStorage.getItem('vox.characters')).toBeNull()
    expect(loadActiveId()).toBeNull()
  })

  it('normalizes canonical upserts and resolves only exact active records', () => {
    const hero = character()
    const roster = upsertCharacter([], {
      ...hero,
      identity: { ...hero.identity, name: '  Mira  ' },
    })

    expect(roster[0].identity.name).toBe('Mira')
    expect(resolveActive(roster, 'hero-1')).toBe(roster[0])
    expect(sendableHero(roster, 'hero-1')).toBe(roster[0])
    expect(sendableHero(roster, null)).toBeNull()
    expect(sendableHero(roster, 'missing')).toBeNull()
    expect(resolveActive(roster, 'missing')).not.toBe(roster[0])
  })
})
