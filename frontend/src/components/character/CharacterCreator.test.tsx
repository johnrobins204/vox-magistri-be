// @vitest-environment jsdom
import { act } from 'react'
import { createRoot, type Root } from 'react-dom/client'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import { newCharacter, type Character } from '../../lib/character'
import { CharacterCreator } from './CharacterCreator'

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
