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
      .mockRejectedValueOnce(new Error('offline'))
      .mockResolvedValueOnce([])
    await act(async () => root.render(
      <ConsequenceSelector label="Weapons" selectedId="" load={load} onSelect={vi.fn()} />,
    ))
    expect(container.querySelector('[data-catalog-state="error"]')?.textContent)
      .toContain('Weapons catalog could not be loaded')
    await act(async () => container.querySelector<HTMLButtonElement>('button')!.click())
    expect(container.querySelector('[data-catalog-state="empty"]')?.textContent)
      .toContain('No Weapons catalog choices are available')
    expect(load).toHaveBeenCalledTimes(2)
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
})
