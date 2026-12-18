// @vitest-environment jsdom
import { act } from 'react'
import { createRoot, type Root } from 'react-dom/client'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import { newCharacter, type Character } from '../../shared/lib/character'
import type { ClassCatalogEntry } from '../../types'
import { CharacterCreator } from './CharacterCreator'

const classCatalog: ClassCatalogEntry[] = [
  {
    id: 'fighter',
    name: 'Fighter',
    edition: '5.5e',
    source: 'Synthetic SRD',
    publisher: 'Synthetic Publisher',
    third_party: false,
    source_key: 'synthetic-fighter',
    caster_type: 'NONE',
    description: '',
    hit_dice: 'D10',
    primary_abilities: [],
    saving_throws: [],
    subclass_of: null,
    features: [{
      key: 'synthetic-fighting-style',
      name: 'Synthetic Fighting Style',
      desc: 'Choose a fighting style.',
      feature_type: 'CLASS_LEVEL_FEATURE',
      gained_at: [{ level: 1, detail: null }],
    }],
  },
  {
    id: 'wizard',
    name: 'Wizard',
    edition: '5.5e',
    source: 'Synthetic SRD',
    publisher: 'Synthetic Publisher',
    third_party: false,
    source_key: 'synthetic-wizard',
    caster_type: 'WIZARD',
    description: '',
    hit_dice: 'D6',
    primary_abilities: [],
    saving_throws: [],
    subclass_of: null,
    features: [],
  },
  {
    id: 'champion',
    name: 'Champion',
    edition: '5.5e',
    source: 'Synthetic SRD',
    publisher: 'Synthetic Publisher',
    third_party: false,
    source_key: 'synthetic-champion',
    caster_type: null,
    description: '',
    hit_dice: null,
    primary_abilities: [],
    saving_throws: [],
    subclass_of: { key: 'synthetic-fighter', name: 'Fighter' },
    features: [{
      key: 'synthetic-remarkable-athlete',
      name: 'Synthetic Remarkable Athlete',
      desc: 'Athletic bonus.',
      feature_type: 'CLASS_LEVEL_FEATURE',
      gained_at: [{ level: 3, detail: null }],
    }],
  },
  {
    id: 'evoker',
    name: 'Evoker',
    edition: '5.5e',
    source: 'Synthetic SRD',
    publisher: 'Synthetic Publisher',
    third_party: false,
    source_key: 'synthetic-evoker',
    caster_type: null,
    description: '',
    hit_dice: null,
    primary_abilities: [],
    saving_throws: [],
    subclass_of: { key: 'synthetic-wizard', name: 'Wizard' },
    features: [{
      key: 'synthetic-sculpt-spells',
      name: 'Synthetic Sculpt Spells',
      desc: 'Shape evocations.',
      feature_type: 'CLASS_LEVEL_FEATURE',
      gained_at: [{ level: 2, detail: null }],
    }],
  },
]

vi.mock('../../shared/lib/api', async (importOriginal) => {
  const actual = await importOriginal<typeof import('../../shared/lib/api')>()
  return {
    ...actual,
    getClasses: vi.fn(async () => classCatalog),
  }
})

const completeHero = (): Character => ({
  ...newCharacter(),
  id: 'hero-mira',
  identity: {
    ...newCharacter().identity,
    name: 'Mira',
    species_slug: 'human',
    subspecies_slug: 'variant',
    background_slug: 'sage',
    pronouns: 'they/them',
    personality_traits: ['curious'],
  },
  hit_points: {
    ...newCharacter().hit_points,
    current: 8,
    maximum: 12,
    temporary: 3,
    hit_dice_current: { d8: 1 },
    hit_dice_max: { d8: 2 },
  },
  ac: 14,
  conditions: ['Blessed'],
  progression: {
    ...newCharacter().progression,
    classes: [{
      updated_at: '2026-12-12T00:00:00Z',
      class_slug: 'wizard',
      subclass_slug: 'evoker',
      level: 3,
      hit_die_sides: 6,
      hit_dice_used: 1,
    }],
    feats: ['observant'],
  },
  notes: 'Keep this untouched.',
})

function buttonNamed(container: HTMLElement, name: string): HTMLButtonElement {
  const button = Array.from(container.querySelectorAll('button')).find(
    (item) => item.getAttribute('aria-label') === name || item.textContent?.trim() === name,
  )
  if (!button) throw new Error(`Missing button: ${name}`)
  return button
}

function input(container: HTMLElement, path: string): HTMLInputElement | HTMLTextAreaElement {
  const field = container.querySelector<HTMLInputElement | HTMLTextAreaElement>(
    `[data-character-path="${path}"]`,
  )
  if (!field) throw new Error(`Missing field: ${path}`)
  return field
}

function setValue(element: HTMLInputElement | HTMLTextAreaElement, value: string) {
  const prototype = element instanceof HTMLTextAreaElement
    ? HTMLTextAreaElement.prototype
    : HTMLInputElement.prototype
  Object.getOwnPropertyDescriptor(prototype, 'value')?.set?.call(element, value)
  element.dispatchEvent(new Event('input', { bubbles: true }))
  element.dispatchEvent(new Event('change', { bubbles: true }))
}

async function reachRecord(container: HTMLElement) {
  for (let index = 0; index < 8; index += 1) {
    await act(async () => buttonNamed(container, 'Next').click())
  }
}

describe('CharacterCreator', () => {
  let container: HTMLDivElement
  let root: Root

  beforeEach(() => {
    container = document.createElement('div')
    document.body.appendChild(container)
    root = createRoot(container)
  })

  afterEach(() => {
    act(() => root.unmount())
    container.remove()
    vi.unstubAllGlobals()
  })

  it('opens a new complete canonical draft and saves only after Record', async () => {
    const onSave = vi.fn()
    await act(async () => root.render(
      <CharacterCreator
        open
        roster={[]}
        activeId={null}
        onSave={onSave}
        onSelect={vi.fn()}
        onDelete={vi.fn()}
        onClose={vi.fn()}
      />,
    ))
    expect(container.textContent).toContain('No heroes yet')
    await act(async () => buttonNamed(container, 'Forge New Hero').click())
    expect(container.querySelector('[data-wizard-heading]')?.textContent).toBe('Identity & Origin')
    await act(async () => setValue(
      container.querySelector('[data-character-path="identity.name"]')!,
      'New Hero',
    ))
    await reachRecord(container)
    expect(onSave).not.toHaveBeenCalled()
    await act(async () => buttonNamed(container, 'Save character').click())
    expect(onSave).toHaveBeenCalledTimes(1)
    expect(onSave.mock.calls[0][0]).toMatchObject({
      identity: { name: 'New Hero' },
      inventory: { equipment: { weapons: [], armor: [], wondrous_items: [] } },
      ruleset: '5.5e',
    })
  })

  it('clones existing characters and preserves unedited canonical paths', async () => {
    const original = completeHero()
    const onSave = vi.fn()
    await act(async () => root.render(
      <CharacterCreator
        open
        roster={[original]}
        activeId={original.id}
        onSave={onSave}
        onSelect={vi.fn()}
        onDelete={vi.fn()}
        onClose={vi.fn()}
      />,
    ))
    await act(async () => buttonNamed(container, '✎').click())
    await act(async () => setValue(
      container.querySelector('[data-character-path="identity.name"]')!,
      'Mira Stone',
    ))
    expect(original.identity.name).toBe('Mira')
    await reachRecord(container)
    await act(async () => buttonNamed(container, 'Save character').click())
    const saved = onSave.mock.calls[0][0] as Character
    expect(saved.identity.name).toBe('Mira Stone')
    expect(saved.treasure).toEqual(original.treasure)
    expect(saved.inventory).toEqual(original.inventory)
    expect(saved.notes).toBe(original.notes)
    expect(saved).not.toHaveProperty('lineage')
  })

  it('saves and reopens class selections without changing mechanics or other canonical data', async () => {
    const original = completeHero()
    const before = structuredClone(original)
    const onSave = vi.fn()
    const props = {
      open: true,
      roster: [original],
      activeId: original.id,
      onSave,
      onSelect: vi.fn(),
      onDelete: vi.fn(),
      onClose: vi.fn(),
    }
    await act(async () => root.render(<CharacterCreator {...props} />))
    await act(async () => buttonNamed(container, '✎').click())
    await act(async () => buttonNamed(container, 'Next').click())

    await act(async () => container.querySelector<HTMLButtonElement>(
      '[aria-label="Class track 1 catalog"] [data-consequence-id="fighter"]',
    )!.click())
    expect(onSave).not.toHaveBeenCalled()
    expect(input(container, 'progression.classes.0.subclass_slug')).toHaveProperty('value', 'evoker')
    await act(async () => container.querySelector<HTMLButtonElement>(
      '[aria-label="Subclass track 1 catalog"] [data-consequence-id="champion"]',
    )!.click())
    for (let index = 0; index < 7; index += 1) {
      await act(async () => buttonNamed(container, 'Next').click())
    }
    await act(async () => buttonNamed(container, 'Save character').click())

    const saved = onSave.mock.calls[0][0] as Character
    const expected = structuredClone(before)
    expected.progression.classes[0].class_slug = 'fighter'
    expected.progression.classes[0].subclass_slug = 'champion'
    expect(saved).toEqual(expected)

    await act(async () => root.render(
      <CharacterCreator {...props} roster={[saved]} activeId={saved.id} />,
    ))
    await act(async () => buttonNamed(container, '✎').click())
    await act(async () => buttonNamed(container, 'Next').click())
    expect(input(container, 'progression.classes.0.class_slug')).toHaveProperty('value', 'fighter')
    expect(input(container, 'progression.classes.0.subclass_slug')).toHaveProperty('value', 'champion')
  })

  it('round-trips each change to a multiclass track without changing any other canonical value', async () => {
    const original = completeHero()
    original.progression.classes.unshift({
      updated_at: '2025-01-02T03:04:05Z',
      class_slug: 'fighter',
      subclass_slug: 'champion',
      level: 5,
      hit_die_sides: 10,
      hit_dice_used: 3,
    })
    original.progression.xp = 12345
    original.proficiencies.skills = ['arcana', 'history']
    original.skills.misc_skill_bonuses.arcana = 2
    original.economy_profile.resources.features['custom-feature'] = {
      updated_at: '2025-01-02T03:04:05Z',
      remaining: 1,
      maximum: 3,
      recharge_on: 'long_rest',
    }
    const before = structuredClone(original)
    const fetchMock = vi.fn(async (_url: string, _init?: RequestInit) =>
      new Response('{}', { status: 200 }),
    )
    vi.stubGlobal('fetch', fetchMock)
    const onSave = vi.fn()
    const props = {
      open: true,
      roster: [original],
      activeId: original.id,
      onSave,
      onSelect: vi.fn(),
      onDelete: vi.fn(),
      onClose: vi.fn(),
    }
    await act(async () => root.render(<CharacterCreator {...props} />))
    await act(async () => buttonNamed(container, '✎').click())
    await act(async () => buttonNamed(container, 'Next').click())
    await act(async () => container.querySelector<HTMLButtonElement>(
      '[aria-label="Class track 2 catalog"] [data-consequence-id="fighter"]',
    )!.click())
    expect(onSave).not.toHaveBeenCalled()
    expect(input(container, 'progression.classes.1.subclass_slug')).toHaveProperty('value', 'evoker')
    for (let index = 0; index < 7; index += 1) {
      await act(async () => buttonNamed(container, 'Next').click())
    }
    await act(async () => buttonNamed(container, 'Save character').click())
    const afterClass = onSave.mock.calls[0][0] as Character
    const expected = structuredClone(before)
    expected.progression.classes[1].class_slug = 'fighter'
    expect(afterClass).toEqual(expected)

    await act(async () => root.render(<CharacterCreator {...props} roster={[afterClass]} />))
    await act(async () => buttonNamed(container, '✎').click())
    await act(async () => buttonNamed(container, 'Next').click())
    expect(input(container, 'progression.classes.1.class_slug')).toHaveProperty('value', 'fighter')
    expect(input(container, 'progression.classes.1.subclass_slug')).toHaveProperty('value', 'evoker')
    await act(async () => container.querySelector<HTMLButtonElement>(
      '[aria-label="Subclass track 2 catalog"] [data-consequence-id="champion"]',
    )!.click())
    expect(onSave).toHaveBeenCalledTimes(1)
    for (let index = 0; index < 7; index += 1) {
      await act(async () => buttonNamed(container, 'Next').click())
    }
    await act(async () => buttonNamed(container, 'Save character').click())
    const afterSubclass = onSave.mock.calls[1][0] as Character
    expected.progression.classes[1].subclass_slug = 'champion'
    expect(afterSubclass).toEqual(expected)
    expect(original).toEqual(before)
    expect(fetchMock.mock.calls.every(([url, init]) =>
      !url.includes('/characters') || !init?.method || init.method === 'GET',
    )).toBe(true)

    await act(async () => root.render(<CharacterCreator {...props} roster={[afterSubclass]} />))
    await act(async () => buttonNamed(container, '✎').click())
    await act(async () => buttonNamed(container, 'Next').click())
    expect(input(container, 'progression.classes.0.class_slug')).toHaveProperty('value', 'fighter')
    expect(input(container, 'progression.classes.0.subclass_slug')).toHaveProperty('value', 'champion')
    expect(input(container, 'progression.classes.1.class_slug')).toHaveProperty('value', 'fighter')
    expect(input(container, 'progression.classes.1.subclass_slug')).toHaveProperty('value', 'champion')
    for (let index = 0; index < 7; index += 1) {
      await act(async () => buttonNamed(container, 'Next').click())
    }
    await act(async () => buttonNamed(container, 'Save character').click())
    expect(onSave.mock.calls[2][0]).toEqual(expected)
  })

  it('retains roster select, delete, close, cancel, and Escape behavior', async () => {
    const onSelect = vi.fn()
    const onDelete = vi.fn()
    const onClose = vi.fn()
    const hero = completeHero()
    const flat = { ...hero, name: 'Flat Hero', lineage: 'Dwarf' } as unknown as Character
    await act(async () => root.render(
      <CharacterCreator
        open
        roster={[hero, flat]}
        activeId={hero.id}
        onSave={vi.fn()}
        onSelect={onSelect}
        onDelete={onDelete}
        onClose={onClose}
      />,
    ))
    expect(container.textContent).not.toContain('Flat Hero')
    await act(async () => container.querySelector<HTMLButtonElement>('.roster-main')!.click())
    expect(onSelect).toHaveBeenCalledWith(hero.id)
    await act(async () => buttonNamed(container, '🗑').click())
    expect(onDelete).toHaveBeenCalledWith(hero.id)
    await act(async () => buttonNamed(container, '✎').click())
    await act(async () => buttonNamed(container, 'Cancel').click())
    expect(container.querySelector('.roster-list')).not.toBeNull()
    await act(async () => buttonNamed(container, '✎').click())
    await act(async () => document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape' })))
    expect(container.querySelector('.roster-list')).not.toBeNull()
    expect(onClose).not.toHaveBeenCalled()
    await act(async () => document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape' })))
    expect(onClose).toHaveBeenCalledTimes(1)
  })
})
