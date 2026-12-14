// @vitest-environment jsdom
import { act } from 'react'
import { createRoot, type Root } from 'react-dom/client'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import { ConsequenceSelector } from './ConsequenceSelector'
import type { ConsequenceTileOption } from './ConsequenceTile'

const option: ConsequenceTileOption = {
  id: 'elf',
  label: 'Elf',
  summary: 'A lineage.',
  consequences: ['Choose an elven lineage.'],
  provenance: 'SRD',
}

const subclassOption = {
  ...option,
  id: 'champion',
  label: 'Champion',
  parentId: 'fighter',
}

describe('ConsequenceSelector', () => {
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

  it('announces loading, renders success, and exposes selected state', async () => {
    let resolve!: (options: ConsequenceTileOption[]) => void
    const load = vi.fn(() => new Promise<ConsequenceTileOption[]>((done) => {
      resolve = done
    }))
    await act(async () => root.render(
      <ConsequenceSelector label="Species" selectedId="elf" load={load} onSelect={vi.fn()} />,
    ))
    expect(container.querySelector('[data-catalog-state="loading"]')).not.toBeNull()
    await act(async () => resolve([option]))
    expect(container.querySelector('[data-catalog-state="success"]')).not.toBeNull()
    expect(container.querySelector('[data-consequence-id="elf"]')?.getAttribute('aria-pressed'))
      .toBe('true')
  })

  it('distinguishes empty results, failure and retry', async () => {
    const load = vi.fn<() => Promise<ConsequenceTileOption[]>>()
      .mockRejectedValueOnce(new Error('HTTP 503'))
      .mockRejectedValueOnce(new Error('Invalid class catalog response'))
      .mockResolvedValueOnce([])
    await act(async () => root.render(
      <ConsequenceSelector label="Weapons" selectedId="" load={load} onSelect={vi.fn()} />,
    ))
    expect(container.querySelector('[data-catalog-state="error"]')?.textContent)
      .toContain('Weapons catalog could not be loaded')
    await act(async () => container.querySelector<HTMLButtonElement>('button')!.click())
    expect(container.querySelector('[data-catalog-state="error"]')?.textContent)
      .toContain('Weapons catalog could not be loaded')
    await act(async () => container.querySelector<HTMLButtonElement>('button')!.click())
    expect(container.querySelector('[data-catalog-state="empty"]')?.textContent)
      .toContain('No Weapons catalog choices are available')
    expect(load).toHaveBeenCalledTimes(3)
  })

  it('marks missing domains unavailable without inventing consequences', async () => {
    await act(async () => root.render(
      <ConsequenceSelector label="Class and subclass" selectedId="" onSelect={vi.fn()} />,
    ))
    const unavailable = container.querySelector('[data-catalog-state="unavailable"]')
    expect(unavailable?.textContent).toContain('backend domain is not represented yet')
    expect(unavailable?.textContent).toContain('raw canonical fields')
    expect(container.querySelector('[data-consequence-id]')).toBeNull()
  })

  it('filters subclass choices by the selected parent and preserves a mismatched raw id', async () => {
    const load = vi.fn(async () => [
      { ...option, id: 'fighter', label: 'Fighter', parentId: null },
      subclassOption,
      { ...option, id: 'evoker', label: 'Evoker', parentId: 'wizard' },
    ])
    const onSelect = vi.fn()
    await act(async () => root.render(
      <ConsequenceSelector
        label="Subclass"
        selectedId="champion"
        parentId="wizard"
        filter="subclasses"
        load={load}
        onSelect={onSelect}
      />,
    ))

    expect(container.querySelector('[data-consequence-id="champion"]')).toBeNull()
    expect(container.querySelector('[data-consequence-id="evoker"]')).not.toBeNull()
    expect(container.querySelector('[data-catalog-state="mismatch"]')?.textContent)
      .toContain('champion')
    expect(container.querySelector<HTMLButtonElement>('[data-clear-selection]')?.textContent)
      .toContain('Clear subclass selection')

    await act(async () => container.querySelector<HTMLButtonElement>('[data-clear-selection]')!.click())
    expect(onSelect).toHaveBeenCalledWith('')
  })

  it('distinguishes no parent and no matching subclasses', async () => {
    const load = vi.fn(async () => [
      { ...option, id: 'fighter', label: 'Fighter', parentId: null },
      subclassOption,
    ])
    await act(async () => root.render(
      <ConsequenceSelector
        label="Subclass"
        selectedId=""
        filter="subclasses"
        load={load}
        onSelect={vi.fn()}
      />,
    ))
    expect(container.querySelector('[data-catalog-state="no-parent"]')).not.toBeNull()
    expect(load).not.toHaveBeenCalled()

    await act(async () => root.render(
      <ConsequenceSelector
        label="Subclass"
        selectedId=""
        parentId="wizard"
        filter="subclasses"
        load={load}
        onSelect={vi.fn()}
      />,
    ))
    expect(container.querySelector('[data-catalog-state="no-matching"]')).not.toBeNull()
  })

  it('ignores a stale response after its parent changes', async () => {
    let resolveFighter!: (options: Array<ConsequenceTileOption & { parentId?: string | null }>) => void
    const load = vi.fn((parentId: string | null) => parentId === 'fighter'
      ? new Promise<Array<ConsequenceTileOption & { parentId?: string | null }>>((resolve) => {
        resolveFighter = resolve
      })
      : Promise.resolve([{ ...option, id: 'evoker', label: 'Evoker', parentId: 'wizard' }]))

    await act(async () => root.render(
      <ConsequenceSelector
        label="Subclass"
        selectedId=""
        parentId="fighter"
        filter="subclasses"
        load={load}
        onSelect={vi.fn()}
      />,
    ))
    await act(async () => root.render(
      <ConsequenceSelector
        label="Subclass"
        selectedId=""
        parentId="wizard"
        filter="subclasses"
        load={load}
        onSelect={vi.fn()}
      />,
    ))
    expect(container.querySelector('[data-consequence-id="evoker"]')).not.toBeNull()

    await act(async () => resolveFighter([
      { ...option, id: 'champion', label: 'Champion', parentId: 'fighter' },
    ]))
    expect(container.querySelector('[data-consequence-id="champion"]')).toBeNull()
    expect(container.querySelector('[data-consequence-id="evoker"]')).not.toBeNull()
  })
})
