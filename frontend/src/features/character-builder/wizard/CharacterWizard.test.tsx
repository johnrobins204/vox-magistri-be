// @vitest-environment jsdom
import { act } from 'react'
import { createRoot, type Root } from 'react-dom/client'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import { newCharacter, type Character } from '../../../shared/lib/character'
import type { ClassCatalogEntry } from '../../../types'
import { CharacterWizard } from './CharacterWizard'

const classCatalog: ClassCatalogEntry[] = [
  {
    id: 'fighter',
    name: 'Fighter',
    edition: '5.5e',
    source: 'Synthetic SRD',
    publisher: 'Synthetic Publisher',
    third_party: false,
    source_key: 'synthetic-fighter',
    document_key: 'synthetic',
    document_version: null,
    caster_type: 'NONE',
    description: '',
    hit_dice: 'D10',
    primary_abilities: [],
    saving_throws: [],
    subclass_of: null,
    features: [
      {
        key: 'synthetic-fighting-style',
        name: 'Synthetic Fighting Style',
        desc: 'Choose a fighting style.',
        feature_type: 'CLASS_LEVEL_FEATURE',
        gained_at: [{ level: 1, detail: null }],
      },
    ],
  },
  {
    id: 'wizard',
    name: 'Wizard',
    edition: '5.5e',
    source: 'Synthetic SRD',
    publisher: 'Synthetic Publisher',
    third_party: false,
    source_key: 'synthetic-wizard',
    document_key: 'synthetic',
    document_version: null,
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
    document_key: 'synthetic',
    document_version: null,
    caster_type: null,
    description: '',
    hit_dice: null,
    primary_abilities: [],
    saving_throws: [],
    subclass_of: { key: 'synthetic-fighter', name: 'Fighter' },
    features: [
      {
        key: 'synthetic-remarkable-athlete',
        name: 'Synthetic Remarkable Athlete',
        desc: 'Athletic bonus.',
        feature_type: 'CLASS_LEVEL_FEATURE',
        gained_at: [{ level: 3, detail: null }],
      },
    ],
  },
  {
    id: 'evoker',
    name: 'Evoker',
    edition: '5.5e',
    source: 'Synthetic SRD',
    publisher: 'Synthetic Publisher',
    third_party: false,
    source_key: 'synthetic-evoker',
    document_key: 'synthetic',
    document_version: null,
    caster_type: null,
    description: '',
    hit_dice: null,
    primary_abilities: [],
    saving_throws: [],
    subclass_of: { key: 'synthetic-wizard', name: 'Wizard' },
    features: [
      {
        key: 'synthetic-sculpt-spells',
        name: 'Synthetic Sculpt Spells',
        desc: 'Shape evocations.',
        feature_type: 'CLASS_LEVEL_FEATURE',
        gained_at: [{ level: 2, detail: null }],
      },
    ],
  },
]

const catalogMocks = vi.hoisted(() => ({
  getSpecies: vi.fn(async () => [{
    id: 'elf',
    name: 'Elf',
    edition: '5.5e' as const,
    source: 'SRD',
    publisher: 'Wizards',
    third_party: false,
    source_key: 'srd-elf',
    document_key: 'srd-2024',
    document_version: null,
    description: 'A catalog species.',
    residual: {
      traits: [{ name: 'Elven Lineage', desc: 'Choose an elven lineage.' }],
    },
  }]),
  getWeapons: vi.fn(async () => [{
    id: 'longsword',
    name: 'Longsword',
    edition: '5.5e' as const,
    source: 'SRD',
    publisher: 'Wizards',
    third_party: false,
    source_key: 'srd-longsword',
    document_key: 'srd-2024',
    document_version: null,
    damage_dice: '1d8',
    damage_type: 'slashing',
    properties: ['versatile'],
    range: 5,
    long_range: 5,
    distance_unit: 'ft',
    is_simple: false,
    is_improvised: false,
  }]),
  getClasses: vi.fn(async () => classCatalog),
}))

vi.mock('../../../shared/lib/api', () => catalogMocks)

const STEP_HEADINGS = [
  'Identity & Origin',
  'Class & Progression',
  'Abilities & Proficiencies',
  'Combat & Resources',
  'Equipment & Treasure',
  'Spellcasting',
  'Story',
  'Assets',
  'Record',
]

function button(container: HTMLElement, name: string): HTMLButtonElement {
  const match = Array.from(container.querySelectorAll('button')).find(
    (item) => item.textContent?.trim() === name,
  )
  if (!match) throw new Error(`Missing button: ${name}`)
  return match
}

function input(container: HTMLElement, path: string): HTMLInputElement | HTMLTextAreaElement {
  const match = container.querySelector<HTMLInputElement | HTMLTextAreaElement>(
    `[data-character-path="${path}"]`,
  )
  if (!match) throw new Error(`Missing field: ${path}`)
  return match
}

function setValue(element: HTMLInputElement | HTMLTextAreaElement, value: string) {
  const prototype = element instanceof HTMLTextAreaElement
    ? HTMLTextAreaElement.prototype
    : HTMLInputElement.prototype
  const setter = Object.getOwnPropertyDescriptor(prototype, 'value')?.set
  setter?.call(element, value)
  element.dispatchEvent(new Event('input', { bubbles: true }))
  element.dispatchEvent(new Event('change', { bubbles: true }))
}

describe('CharacterWizard', () => {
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
  })

  it('uses sheet order, retains a cloned draft, transfers focus, and saves only at Record', async () => {
    const original = newCharacter()
    original.identity.name = 'Mira'
    original.notes = 'Preserve me'
    const onSave = vi.fn()
    await act(async () => root.render(
      <CharacterWizard
        initialCharacter={original}
        existing
        onSave={onSave}
        onCancel={vi.fn()}
      />,
    ))

    expect(Array.from(container.querySelectorAll('[data-step-label]')).map(
      (item) => item.textContent,
    )).toEqual(STEP_HEADINGS)
    expect(document.activeElement).toBe(
      container.querySelector('[data-wizard-heading]'),
    )

    await act(async () => setValue(input(container, 'identity.name'), 'Mira Stone'))
    expect(original.identity.name).toBe('Mira')
    for (let index = 1; index < STEP_HEADINGS.length; index += 1) {
      await act(async () => button(container, 'Next').click())
      expect(container.querySelector('[data-wizard-heading]')?.textContent)
        .toBe(STEP_HEADINGS[index])
      expect(document.activeElement).toBe(
        container.querySelector('[data-wizard-heading]'),
      )
    }
    expect(onSave).not.toHaveBeenCalled()
    expect(button(container, 'Save character').disabled).toBe(false)
    await act(async () => button(container, 'Save character').click())
    expect(onSave).toHaveBeenCalledTimes(1)
    expect(onSave.mock.calls[0][0]).toMatchObject({
      identity: { name: 'Mira Stone' },
      notes: 'Preserve me',
    })
  })

  it('keeps Previous data and blocks navigation and save on invalid canonical fields', async () => {
    const onSave = vi.fn()
    const character = newCharacter()
    await act(async () => root.render(
      <CharacterWizard
        initialCharacter={character}
        onSave={onSave}
        onCancel={vi.fn()}
      />,
    ))
    await act(async () => setValue(input(container, 'identity.name'), ''))
    await act(async () => button(container, 'Next').click())
    expect(container.querySelector('[role="alert"]')?.textContent).toContain('identity.name')
    expect(container.querySelector('[data-wizard-heading]')?.textContent).toBe('Identity & Origin')

    await act(async () => setValue(input(container, 'identity.name'), 'Valid Hero'))
    await act(async () => button(container, 'Next').click())
    await act(async () => button(container, 'Previous').click())
    expect(input(container, 'identity.name')).toHaveProperty('value', 'Valid Hero')
    await act(async () => button(container, 'Cancel').click())
    expect(onSave).not.toHaveBeenCalled()
  })

  it('Escape cancels the wizard without emitting a save', async () => {
    const onCancel = vi.fn()
    const character: Character = newCharacter()
    await act(async () => root.render(
      <CharacterWizard
        initialCharacter={character}
        onSave={vi.fn()}
        onCancel={onCancel}
      />,
    ))
    await act(async () => {
      document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape' }))
    })
    expect(onCancel).toHaveBeenCalledTimes(1)
  })

  it('round-trips species and weapon tile selections without replacing unrelated values', async () => {
    const original = newCharacter()
    original.identity.name = 'Catalog Hero'
    original.identity.background_slug = 'custom-background'
    original.notes = 'Keep this canonical text'
    original.inventory.equipment.weapons.push({
      updated_at: original.updated_at,
      id: 'instance-1',
      item_slug: 'custom-sword',
      name: 'Family blade',
      quantity: 1,
      unit_weight_lb: 3,
      unit_value_gp: 15,
      rarity: 'uncommon',
      magical: true,
      requires_attunement: true,
      attuned: false,
      container_id: 'pack',
      notes: 'Do not replace',
      weapon_slug: 'custom-sword',
      equipped_slot: 'off_hand',
      damage_dice: '1d6',
      damage_type: 'piercing',
      versatile_dice: 'custom',
      weapon_properties: ['finesse'],
      range_normal: 5,
      range_long: 5,
      attack_bonus: 2,
      damage_bonus: 3,
    })
    const onSave = vi.fn()
    await act(async () => root.render(
      <CharacterWizard
        initialCharacter={original}
        onSave={onSave}
        onCancel={vi.fn()}
      />,
    ))
    await act(async () => {
      container.querySelector<HTMLButtonElement>('[data-consequence-id="elf"]')?.click()
    })
    for (let index = 0; index < 4; index += 1) {
      await act(async () => button(container, 'Next').click())
    }
    expect(container.querySelector('[data-wizard-heading]')?.textContent).toBe('Equipment & Treasure')
    await act(async () => {
      container.querySelector<HTMLButtonElement>('[data-consequence-id="longsword"]')?.click()
    })
    for (let index = 4; index < STEP_HEADINGS.length - 1; index += 1) {
      await act(async () => button(container, 'Next').click())
    }
    await act(async () => button(container, 'Save character').click())

    expect(onSave).toHaveBeenCalledTimes(1)
    const saved = onSave.mock.calls[0][0] as Character
    expect(saved.identity).toMatchObject({
      species_slug: 'elf',
      background_slug: 'custom-background',
    })
    expect(saved.notes).toBe('Keep this canonical text')
    expect(saved.inventory.equipment.weapons[0]).toMatchObject({
      id: 'instance-1',
      notes: 'Do not replace',
      versatile_dice: 'custom',
      equipped_slot: 'off_hand',
      attack_bonus: 2,
      damage_bonus: 3,
      weapon_slug: 'longsword',
      damage_dice: '1d8',
      damage_type: 'slashing',
      weapon_properties: ['versatile'],
    })
    expect(catalogMocks.getSpecies).toHaveBeenCalled()
    expect(catalogMocks.getWeapons).toHaveBeenCalled()
  })

  it('filters class and subclass tiles per track and patches only the selected canonical ids', async () => {
    const original = newCharacter()
    original.identity.name = 'Multiclass Hero'
    original.notes = 'Unrelated canonical notes.'
    original.progression.classes = [
      {
        updated_at: original.updated_at,
        class_slug: 'fighter',
        subclass_slug: 'champion',
        level: 4,
        hit_die_sides: 10,
        hit_dice_used: 2,
      },
      {
        updated_at: original.updated_at,
        class_slug: 'wizard',
        subclass_slug: 'evoker',
        level: 3,
        hit_die_sides: 6,
        hit_dice_used: 1,
      },
    ]
    const onSave = vi.fn()
    await act(async () => root.render(
      <CharacterWizard
        initialCharacter={original}
        onSave={onSave}
        onCancel={vi.fn()}
      />,
    ))
    await act(async () => button(container, 'Next').click())

    const firstClass = container.querySelector<HTMLElement>(
      '[aria-label="Class track 1 catalog"]',
    )!
    const firstSubclass = container.querySelector<HTMLElement>(
      '[aria-label="Subclass track 1 catalog"]',
    )!
    const secondSubclass = container.querySelector<HTMLElement>(
      '[aria-label="Subclass track 2 catalog"]',
    )!
    expect(firstClass.querySelector('[data-consequence-id="fighter"]')?.textContent)
      .toContain('Hit die: D10')
    expect(firstClass.querySelector('[data-consequence-id="fighter"]')?.textContent)
      .toContain('Reference feature at level 1 (not granted)')
    expect(firstSubclass.querySelector('[data-consequence-id="champion"]')).not.toBeNull()
    expect(firstSubclass.querySelector('[data-consequence-id="evoker"]')).toBeNull()
    expect(secondSubclass.querySelector('[data-consequence-id="evoker"]')).not.toBeNull()
    expect(firstSubclass.querySelector('[data-consequence-id="champion"]')?.getAttribute('aria-pressed'))
      .toBe('true')

    await act(async () => firstClass.querySelector<HTMLButtonElement>(
      '[data-consequence-id="wizard"]',
    )!.click())
    expect(input(container, 'progression.classes.0.class_slug')).toHaveProperty('value', 'wizard')
    expect(input(container, 'progression.classes.0.subclass_slug')).toHaveProperty('value', 'champion')
    expect(input(container, 'progression.classes.1.class_slug')).toHaveProperty('value', 'wizard')
    expect(input(container, 'progression.classes.1.subclass_slug')).toHaveProperty('value', 'evoker')
    expect(container.querySelector('[data-catalog-state="mismatch"]')?.textContent)
      .toContain('champion')
    expect(container.querySelector('[data-consequence-id="champion"]')).toBeNull()
    expect(container.querySelector('[data-consequence-id="evoker"]')).not.toBeNull()

    await act(async () => container.querySelector<HTMLButtonElement>(
      '[aria-label="Subclass track 1 catalog"] [data-consequence-id="evoker"]',
    )!.click())
    expect(input(container, 'progression.classes.0.subclass_slug')).toHaveProperty('value', 'evoker')
    expect(original.progression.classes[0].class_slug).toBe('fighter')
    expect(original.progression.classes[0].subclass_slug).toBe('champion')
    expect(original.notes).toBe('Unrelated canonical notes.')
    expect(onSave).not.toHaveBeenCalled()
  })

  it('keeps unknown subclass slugs editable until explicitly cleared', async () => {
    const original = newCharacter()
    original.identity.name = 'Unknown Subclass Hero'
    original.progression.classes = [{
      updated_at: original.updated_at,
      class_slug: 'fighter',
      subclass_slug: 'homebrew-path',
      level: 2,
      hit_die_sides: 10,
      hit_dice_used: 0,
    }]
    const onSave = vi.fn()
    await act(async () => root.render(
      <CharacterWizard
        initialCharacter={original}
        onSave={onSave}
        onCancel={vi.fn()}
      />,
    ))
    await act(async () => button(container, 'Next').click())
    expect(input(container, 'progression.classes.0.subclass_slug')).toHaveProperty(
      'value',
      'homebrew-path',
    )
    expect(container.querySelector('[data-catalog-state="mismatch"]')?.textContent)
      .toContain('homebrew-path')

    await act(async () => container.querySelector<HTMLButtonElement>(
      '[aria-label="Class track 1 catalog"] [data-consequence-id="wizard"]',
    )!.click())
    expect(input(container, 'progression.classes.0.subclass_slug')).toHaveProperty(
      'value',
      'homebrew-path',
    )
    await act(async () => container.querySelector<HTMLButtonElement>(
      '[data-clear-selection]',
    )!.click())
    expect(input(container, 'progression.classes.0.subclass_slug')).toHaveProperty('value', '')
    expect(input(container, 'progression.classes.0.level')).toHaveProperty('value', '2')
    expect(input(container, 'progression.classes.0.hit_die_sides')).toHaveProperty('value', '10')
    expect(onSave).not.toHaveBeenCalled()
  })

  it('exposes focusable native class and subclass buttons for keyboard activation', async () => {
    const character = newCharacter()
    character.progression.classes = [{
      updated_at: character.updated_at,
      class_slug: 'fighter',
      subclass_slug: 'champion',
      level: 4,
      hit_die_sides: 10,
      hit_dice_used: 2,
    }]
    await act(async () => root.render(
      <CharacterWizard initialCharacter={character} onSave={vi.fn()} onCancel={vi.fn()} />,
    ))
    await act(async () => button(container, 'Next').click())
    const classTile = container.querySelector<HTMLButtonElement>(
      '[aria-label="Class track 1 catalog"] [data-consequence-id="wizard"]',
    )!
    expect(classTile.tagName).toBe('BUTTON')
    expect(classTile.type).toBe('button')
    classTile.focus()
    expect(document.activeElement).toBe(classTile)
    expect(classTile.getAttribute('aria-pressed')).toBe('false')
    // jsdom does not synthesize the native button click for Enter or Space.
    // Dispatch the key and emulate that browser default only if not prevented.
    await act(async () => {
      if (classTile.dispatchEvent(new KeyboardEvent('keydown', {
        key: 'Enter', bubbles: true, cancelable: true,
      }))) classTile.click()
    })
    expect(input(container, 'progression.classes.0.class_slug')).toHaveProperty('value', 'wizard')
    expect(classTile.getAttribute('aria-pressed')).toBe('true')

    const subclassTile = container.querySelector<HTMLButtonElement>(
      '[aria-label="Subclass track 1 catalog"] [data-consequence-id="evoker"]',
    )!
    expect(subclassTile.tagName).toBe('BUTTON')
    expect(subclassTile.type).toBe('button')
    subclassTile.focus()
    expect(document.activeElement).toBe(subclassTile)
    await act(async () => {
      const down = subclassTile.dispatchEvent(new KeyboardEvent('keydown', {
        key: ' ', bubbles: true, cancelable: true,
      }))
      const up = subclassTile.dispatchEvent(new KeyboardEvent('keyup', {
        key: ' ', bubbles: true, cancelable: true,
      }))
      if (down && up) subclassTile.click()
    })
    expect(input(container, 'progression.classes.0.subclass_slug')).toHaveProperty('value', 'evoker')
    expect(subclassTile.getAttribute('aria-pressed')).toBe('true')
  })
})
