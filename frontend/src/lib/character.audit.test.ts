import { afterEach, describe, expect, it, vi } from 'vitest'

import typesSource from '../types.ts?raw'
import { createSession } from './api'
import { toCharacterIn, type Character } from './character'
import {
  InvalidDocumentError,
  parseCharacterDocumentJson,
} from './characterDocument'

afterEach(() => {
  vi.unstubAllGlobals()
})

describe('character type ownership', () => {
  it('keeps character application code out of the shared wire type module', () => {
    expect(typesSource).not.toMatch(
      /from\s+['"]\.\/lib\/character['"]/,
    )
  })

  it('preserves the normalized character wire projection', () => {
    const character: Character = {
      id: 'x'.repeat(70),
      name: '  Rowan  ',
      lineage: '  Moon Elf  ',
      charClass: '  Ranger  ',
      speciesId: 'Moon Elf',
      level: 24,
      hpCurrent: 400,
      hpMax: 1000,
      ac: -2,
      abilities: {
        STR: 2,
        DEX: 21,
        CON: Number.NaN,
        INT: 11,
        WIS: 14,
        CHA: 10,
      },
      conditions: ['  Blessed  ', '', 'x'.repeat(45)],
    }

    expect(toCharacterIn(character)).toEqual({
      id: 'x'.repeat(64),
      name: 'Rowan',
      lineage: 'Moon Elf',
      species_id: null,
      char_class: 'Ranger',
      level: 20,
      hp_current: 400,
      hp_max: 999,
      ac: 0,
      abilities: {
        STR: 3,
        DEX: 20,
        CON: 10,
        INT: 11,
        WIS: 14,
        CHA: 10,
      },
      conditions: ['Blessed', 'x'.repeat(40)],
    })
  })

  it('preserves character document parsing and invalid-data behavior', () => {
    const document = {
      format: 'vox-character',
      formatVersion: 1,
      characterId: 'hero-1',
      revision: {
        revision: 1,
        createdAt: '2026-01-01T00:00:00.000Z',
        modifiedAt: '2026-01-01T00:00:00.000Z',
      },
      character: {
        id: 'hero-1',
        name: 'Rowan',
        lineage: 'Moon Elf',
        charClass: 'Ranger',
        level: 3,
        hpCurrent: 12,
        hpMax: 12,
        ac: 15,
        abilities: { STR: 10, DEX: 16, CON: 12, INT: 11, WIS: 14, CHA: 9 },
        conditions: [],
      },
    }

    expect(parseCharacterDocumentJson(JSON.stringify(document))).toEqual(document)
    expect(() => parseCharacterDocumentJson('not json')).toThrow(InvalidDocumentError)
    expect(() =>
      parseCharacterDocumentJson(
        JSON.stringify({
          ...document,
          character: { ...document.character, abilities: {} },
        }),
      ),
    ).toThrow(InvalidDocumentError)
  })

  it('emits the unchanged API character JSON', async () => {
    const fetchMock = vi.fn().mockResolvedValue(
      new Response(JSON.stringify({ session_id: 'session-1', capabilities: {} }), {
        status: 200,
      }),
    )
    vi.stubGlobal('fetch', fetchMock)

    await createSession({
      ...parseCharacterDocumentJson(
        JSON.stringify({
          format: 'vox-character',
          formatVersion: 1,
          characterId: 'hero-1',
          revision: {
            revision: 1,
            createdAt: '2026-01-01T00:00:00.000Z',
            modifiedAt: '2026-01-01T00:00:00.000Z',
          },
          character: {
            id: 'hero-1',
            name: 'Rowan',
            lineage: 'Moon Elf',
            speciesId: 'elf',
            charClass: 'Ranger',
            level: 3,
            hpCurrent: 12,
            hpMax: 12,
            ac: 15,
            abilities: {
              STR: 10,
              DEX: 16,
              CON: 12,
              INT: 11,
              WIS: 14,
              CHA: 9,
            },
            conditions: [],
          },
        }),
      ).character,
    })

    const [, init] = fetchMock.mock.calls[0] as [string, RequestInit]
    expect(JSON.parse(String(init?.body))).toEqual({
      character: {
        id: 'hero-1',
        name: 'Rowan',
        lineage: 'Moon Elf',
        species_id: 'elf',
        char_class: 'Ranger',
        level: 3,
        hp_current: 12,
        hp_max: 12,
        ac: 15,
        abilities: {
          STR: 10,
          DEX: 16,
          CON: 12,
          INT: 11,
          WIS: 14,
          CHA: 9,
        },
        conditions: [],
      },
    })
  })
})
