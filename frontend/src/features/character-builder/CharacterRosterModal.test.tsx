// @vitest-environment jsdom
import { act } from 'react'
import { createRoot, type Root } from 'react-dom/client'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import { newCharacter } from '../../shared/lib/character'
import type { CharacterResp } from '../../types'
import { deleteCharacter, listCharacters, updateCharacter } from '../../shared/lib/api'
import { CharacterRosterModal } from './CharacterRosterModal'

vi.mock('../../shared/lib/api', () => ({
  listCharacters: vi.fn(),
  updateCharacter: vi.fn(),
  deleteCharacter: vi.fn(),
}))

const timestamp = '2026-12-13T12:00:00Z'

function character(id: string, name = 'Mira'): CharacterResp {
  const treasure = {
    updated_at: timestamp,
    purse: { updated_at: timestamp, cp: 0, sp: 0, ep: 0, gp: 12, pp: 0 },
    valuables: [{
      updated_at: timestamp,
      name: 'Glass moon',
      category: 'gem' as const,
      unit_value_gp: 0,
      quantity: 1,
      unit_weight_lb: 0,
      appraised: false,
      notes: '',
      location: '',
    }],
    coin_weight_divisor: 50,
  }

  return {
    updated_at: timestamp,
    id,
    identity: {
      updated_at: timestamp,
      species_slug: 'elf',
      subspecies_slug: '',
      background_slug: 'sage',
      alignment: null,
      pronouns: 'they/them',
      name,
      age: '0',
      height: '',
      weight: '',
      eyes: 'silver',
      skin: '',
      hair: '',
      appearance: '',
      personality_traits: ['curious'],
      ideals: [],
      bonds: [],
      flaws: [],
      backstory: '',
    },
    proficiencies: {
      updated_at: timestamp,
      saving_throws: [],
      half_skills: [],
      skills: ['arcana'],
      expertise: [],
      armor: [],
      weapons: [],
      tools: [],
      languages: ['Common'],
    },
    hit_points: {
      updated_at: timestamp,
      current: 0,
      maximum: 9,
      temporary: 0,
      hit_dice_current: { d6: 0 },
      hit_dice_max: { d6: 3 },
      death_successes: 0,
      death_failures: 0,
    },
    ac: 14,
    abilities: {
      updated_at: timestamp,
      strength: 8,
      dexterity: 16,
      constitution: 12,
      intelligence: 18,
      wisdom: 13,
      charisma: 10,
    },
    conditions: [],
    treasure,
    notes: '',
    inventory: {
      updated_at: timestamp,
      equipment: {
        updated_at: timestamp,
        weapons: [{
          updated_at: timestamp,
          id: 'weapon-1',
          item_slug: 'quarterstaff',
          name: 'Ash staff',
          quantity: 1,
          unit_weight_lb: 0,
          unit_value_gp: 0,
          rarity: 'common',
          magical: false,
          requires_attunement: false,
          attuned: false,
          container_id: null,
          notes: '',
          weapon_slug: 'quarterstaff',
          equipped_slot: 'main_hand',
          damage_dice: '1d6',
          damage_type: 'bludgeoning',
          versatile_dice: '1d8',
          weapon_properties: [],
          range_normal: 0,
          range_long: 0,
          attack_bonus: 0,
          damage_bonus: 0,
        }],
        armor: [],
        wondrous_items: [],
        max_attuned_items: 3,
      },
      consumables: [],
      general_items: [],
      quest_items: [],
      containers: [],
    },
    mounts_and_vehicles: [],
    strongholds: [{
      updated_at: timestamp,
      id: 'keep-1',
      name: 'North Tower',
      asset_type: 'tower',
      location: '',
      treasury: treasure,
      upkeep_gp_per_tenday: 0,
      facilities: [{
        updated_at: timestamp,
        id: 'facility-1',
        name: 'Archive',
        facility_type: 'study',
        tier: 0,
        operational: false,
        notes: '',
      }],
      retainers: [],
      notes: '',
    }],
    ruleset: '5.5e',
    economy_profile: {
      updated_at: timestamp,
      combat_stats: {
        updated_at: timestamp,
        speed_walk: 30,
        speed_fly: 0,
        speed_swim: 0,
        speed_climb: 0,
        speed_burrow: 0,
        armor_class: 14,
        initiative_bonus: 0,
        passive_perception: 0,
        passive_investigation: 0,
        passive_insight: 0,
      },
      resources: {
        updated_at: timestamp,
        features: {},
        inventory_charges: {},
      },
    },
    spellcasting: {
      updated_at: timestamp,
      spellcasting_ability: null,
      slots: {},
      pact_slots: null,
      spells: [],
      dc_bonus: 0,
      attack_bonus: 0,
    },
    progression: {
      updated_at: timestamp,
      classes: [],
      xp: 0,
      milestone_leveling: false,
      feats: [],
    },
    skills: {
      updated_at: timestamp,
      misc_skill_bonuses: {},
      misc_save_bonuses: {},
      passive_bonuses: {},
    },
  }
}

describe('CharacterRosterModal', () => {
  let container: HTMLDivElement
  let root: Root

  beforeEach(() => {
    container = document.createElement('div')
    document.body.appendChild(container)
    root = createRoot(container)
    vi.mocked(listCharacters).mockReset()
  })

  afterEach(() => {
    act(() => root.unmount())
    container.remove()
    vi.restoreAllMocks()
  })

  it('keeps response order and IDs while inspecting the complete nested record without rereading', async () => {
    const records = [
      {
        ...character('hero-1', 'Mira'),
        conditions: ['Prone'],
        progression: {
          ...character('hero-1').progression,
          classes: [{
            updated_at: timestamp,
            class_slug: 'wizard',
            subclass_slug: '',
            level: 4,
            hit_die_sides: 6,
            hit_dice_used: 0,
          }, {
            updated_at: timestamp,
            class_slug: 'fighter',
            subclass_slug: '',
            level: 2,
            hit_die_sides: 10,
            hit_dice_used: 0,
          }],
        },
      },
      {
        ...character('hero-2', 'Mira'),
        metadata: { visible: false, attempts: 0, missing: null, entries: [] },
      },
      character('hero-3', 'Nera'),
    ]
    vi.mocked(listCharacters).mockResolvedValue({ characters: records })

    await act(async () => root.render(<CharacterRosterModal open onClose={vi.fn()} />))

    const rows = Array.from(container.querySelectorAll<HTMLButtonElement>('.roster-main'))
    expect(rows.map((row) => row.getAttribute('aria-label'))).toEqual([
      'Inspect Mira (hero-1)',
      'Inspect Mira (hero-2)',
      'Inspect Nera (hero-3)',
    ])
    for (const [index, row] of rows.entries()) {
      await act(async () => row.click())
      expect(container.querySelector('[data-character-details]')?.textContent)
        .toContain(`"id": "${records[index].id}"`)
      await act(async () => {
        Array.from(container.querySelectorAll('button'))
          .find((button) => button.textContent === 'Back to roster')
          ?.click()
      })
    }

    expect(listCharacters).toHaveBeenCalledTimes(1)
    await act(async () => rows[1].click())
    const details = container.querySelector('[data-character-details]')
    expect(details?.textContent).toContain('"metadata": {')
    expect(details?.textContent).toContain('"visible": false')
    expect(details?.textContent).toContain('"attempts": 0')
    expect(details?.textContent).toContain('"missing": null')
    expect(details?.textContent).toContain('"entries": []')
    expect(details?.textContent).toContain('"ruleset": "5.5e"')
    expect(details?.textContent).toContain(`"updated_at": "${timestamp}"`)
    const first = records[0]
    await act(async () => rows[0].click())
    const inspected = container.querySelector('[data-character-summary]')
    expect(inspected?.textContent).toContain(first.identity.name)
    expect(inspected?.textContent).toContain('Level 6')
    expect(inspected?.textContent).toContain('elf wizard')
    expect(inspected?.textContent).toContain('HP 0 / 9')
    expect(inspected?.textContent).toContain('AC 14')
    expect(inspected?.textContent).toContain('STR 8')
    expect(inspected?.textContent).toContain('Prone')
  })

  it('distinguishes loading, failure, retry, and a successfully empty roster', async () => {
    let rejectFirst!: (reason: Error) => void
    vi.mocked(listCharacters)
      .mockImplementationOnce(() => new Promise((_, reject) => { rejectFirst = reject }))
      .mockResolvedValueOnce({ characters: [] })

    await act(async () => root.render(<CharacterRosterModal open onClose={vi.fn()} />))
    expect(container.textContent).toContain('Loading character roster')
    expect(container.textContent).not.toContain('No characters')

    await act(async () => rejectFirst(new Error('Roster unavailable')))
    expect(container.querySelector('[role="alert"]')?.textContent).toContain('Roster unavailable')
    expect(container.textContent).not.toContain('No characters')

    const retry = Array.from(container.querySelectorAll('button')).find((button) => button.textContent === 'Retry')!
    await act(async () => retry.click())
    expect(listCharacters).toHaveBeenCalledTimes(2)
    expect(container.textContent).toContain('No characters')
    expect(container.textContent).not.toContain('Roster unavailable')
  })

  it('has no mutation controls or side effects and discards inspection state when closed', async () => {
    const record = character('hero-private')
    let resolveStale!: (value: { characters: CharacterResp[] }) => void
    vi.mocked(listCharacters)
      .mockImplementationOnce(() => new Promise((resolve) => { resolveStale = resolve }))
      .mockResolvedValueOnce({ characters: [record] })
      .mockResolvedValueOnce({ characters: [] })
    const storageGet = vi.spyOn(Storage.prototype, 'getItem')
    const storageSet = vi.spyOn(Storage.prototype, 'setItem')
    const onClose = vi.fn()

    await act(async () => root.render(<CharacterRosterModal open onClose={onClose} />))
    await act(async () => root.render(<CharacterRosterModal open={false} onClose={onClose} />))
    await act(async () => root.render(<CharacterRosterModal open onClose={onClose} />))
    await act(async () => resolveStale({ characters: [character('stale-private')] }))
    expect(container.textContent).not.toContain('stale-private')

    await act(async () => container.querySelector<HTMLButtonElement>('.roster-main')!.click())

    expect(container.querySelector('input, textarea, select')).toBeNull()
    const actionNames = Array.from(container.querySelectorAll('button'))
      .map((button) => button.getAttribute('aria-label') ?? button.textContent ?? '')
      .join(' ')
    expect(actionNames).not.toMatch(/edit|save|discard|delete/i)
    expect(container.querySelector('form')).toBeNull()
    expect(storageGet).not.toHaveBeenCalled()
    expect(storageSet).not.toHaveBeenCalled()

    await act(async () => root.render(<CharacterRosterModal open={false} onClose={onClose} />))
    await act(async () => root.render(<CharacterRosterModal open onClose={onClose} />))

    expect(listCharacters).toHaveBeenCalledTimes(3)
    expect(container.textContent).toContain('No characters')
    expect(container.textContent).not.toContain('hero-private')
    expect(container.querySelector('[data-character-details]')).toBeNull()
    expect(onClose).not.toHaveBeenCalled()
  })

  it('uses ID-distinct row names and Escape restores row focus before closing the roster', async () => {
    vi.mocked(listCharacters).mockResolvedValue({
      characters: [character('same-name-a'), character('same-name-b')],
    })
    const onClose = vi.fn()
    await act(async () => root.render(<CharacterRosterModal open onClose={onClose} />))

    const second = container.querySelector<HTMLButtonElement>('[aria-label="Inspect Mira (same-name-b)"]')!
    act(() => second.click())
    act(() => document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape' })))

    expect(document.activeElement).toBe(second)
    expect(onClose).not.toHaveBeenCalled()
    expect(container.querySelector('[data-character-details]')).toBeNull()

    act(() => document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape' })))
    expect(onClose).toHaveBeenCalledTimes(1)
    expect(listCharacters).toHaveBeenCalledTimes(1)
  })

  it('supports DB-backed edit, delete, and bring-to-table actions when manageable', async () => {
    const baseHero = newCharacter()
    const hero = {
      ...baseHero,
      id: 'hero-db-1',
      identity: { ...baseHero.identity, name: 'Lyra' },
    }
    const updatedHero = {
      ...hero,
      identity: { ...hero.identity, name: 'Lyra Storm' },
    }
    vi.mocked(listCharacters).mockResolvedValue({ characters: [hero] })
    vi.mocked(updateCharacter).mockResolvedValue(updatedHero)
    vi.mocked(deleteCharacter).mockResolvedValue(undefined)

    const onSelect = vi.fn()
    const onCharacterSaved = vi.fn()
    const onCharacterDeleted = vi.fn()

    await act(async () => root.render(
      <CharacterRosterModal
        open
        activeId={null}
        onSelect={onSelect}
        onCharacterSaved={onCharacterSaved}
        onCharacterDeleted={onCharacterDeleted}
        onClose={vi.fn()}
      />,
    ))

    await act(async () => {
      container.querySelector<HTMLButtonElement>('[aria-label="Bring Lyra to table"]')!.click()
    })
    expect(onSelect).toHaveBeenCalledWith(hero)

    await act(async () => {
      container.querySelector<HTMLButtonElement>('[aria-label="Edit Lyra"]')!.click()
    })
    const nameInput = container.querySelector<HTMLInputElement>('[data-character-path="identity.name"]')!
    await act(async () => {
      const setter = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value')!.set!
      setter.call(nameInput, 'Lyra Storm')
      nameInput.dispatchEvent(new Event('input', { bubbles: true }))
      nameInput.dispatchEvent(new Event('change', { bubbles: true }))
    })
    for (let step = 0; step < 8; step += 1) {
      await act(async () => {
        const nextBtn = Array.from(container.querySelectorAll<HTMLButtonElement>('button'))
          .find((b) => b.textContent?.trim() === 'Next')!
        nextBtn.click()
      })
    }
    await act(async () => {
      const recordBtn = Array.from(container.querySelectorAll<HTMLButtonElement>('button'))
        .find((b) => b.textContent?.trim() === 'Save character')!
      recordBtn.click()
    })
    expect(updateCharacter).toHaveBeenCalledWith('hero-db-1', expect.objectContaining({
      id: 'hero-db-1',
      identity: expect.objectContaining({ name: 'Lyra Storm' }),
    }))
    expect(onCharacterSaved).toHaveBeenCalledWith(updatedHero)

    await act(async () => {
      container.querySelector<HTMLButtonElement>('[aria-label="Delete Lyra Storm"]')!.click()
    })
    expect(deleteCharacter).toHaveBeenCalledWith('hero-db-1')
    expect(onCharacterDeleted).toHaveBeenCalledWith('hero-db-1')
    expect(container.textContent).toContain('No characters in this roster.')
  })
})
