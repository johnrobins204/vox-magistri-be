// @vitest-environment jsdom
import { act } from 'react'
import { createRoot, type Root } from 'react-dom/client'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import { ConsequenceTile } from './ConsequenceTile'

describe('ConsequenceTile', () => {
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

  it('exposes catalog identity, facts, provenance, selection, focus and activation', async () => {
    const onSelect = vi.fn()
    await act(async () => root.render(
      <ConsequenceTile
        id="elf"
        label="Elf"
        summary="A long-lived fey ancestry."
        consequences={['Choose a line of elven ancestry.']}
        provenance="SRD 5.2 · Wizards of the Coast"
        selected
        onSelect={onSelect}
      />,
    ))

    const tile = container.querySelector<HTMLButtonElement>('button')!
    expect(tile.dataset.consequenceId).toBe('elf')
    expect(tile.getAttribute('aria-pressed')).toBe('true')
    expect(tile.textContent).toContain('Elf')
    expect(tile.textContent).toContain('Choose a line of elven ancestry.')
    expect(tile.textContent).toContain('SRD 5.2')
    tile.focus()
    expect(document.activeElement).toBe(tile)
    await act(async () => tile.click())
    expect(onSelect).toHaveBeenCalledWith('elf')
  })
})
