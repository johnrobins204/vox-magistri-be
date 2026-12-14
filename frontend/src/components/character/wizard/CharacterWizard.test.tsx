// @vitest-environment jsdom
import { act } from 'react'
import { createRoot, type Root } from 'react-dom/client'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import { newCharacter, type Character } from '../../../lib/character'
import { CharacterWizard } from './CharacterWizard'

const catalogMocks = vi.hoisted(() => ({
  getSpecies: vi.fn(async () => [{
    id: 'elf',
    name: 'Elf',
    edition: '5.5e' as const,
    source: 'SRD',
    publisher: 'Wizards',
    third_party: false,
    creature_type: 'humanoid',
    description: 'A catalog species.',
    character_creation_implications: 'Choose an elven lineage.',
  }]),
  getWeapons: vi.fn(async () => [{
    id: 'longsword',
    name: 'Longsword',
    edition: '5.5e' as const,
    third_party: false,
    damage_dice: '1d8',
    damage_type: 'slashing',
    properties: ['versatile'],
  }]),
}))

vi.mock('../../../lib/api', () => catalogMocks)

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
})
