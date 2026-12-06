// @vitest-environment jsdom
import { act, useState } from 'react'
import { createRoot, type Root } from 'react-dom/client'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import { Composer } from './Composer'
import type { TurnDraftPlan } from '../lib/api'

describe('Composer lifecycle controls', () => {
  let container: HTMLDivElement
  let root: Root
  beforeEach(() => {
    container = document.createElement('div')
    document.body.appendChild(container)
    root = createRoot(container)
  })
  afterEach(() => { act(() => root.unmount()); container.remove(); vi.restoreAllMocks() })

  it('renders one prompt and named lifecycle controls', () => {
    act(() => root.render(
      <Composer draft="" onDraftChange={() => {}} onPreview={() => {}} onCommit={() => {}} onCancel={() => {}} onRestart={() => {}} />
    ))
    expect(container.querySelectorAll('textarea')).toHaveLength(1)
    expect(container.querySelector('[aria-label="Prompt"]')).not.toBeNull()
    for (const name of ['Preview', 'Commit', 'Cancel', 'Restart']) {
      expect(Array.from(container.querySelectorAll('button')).some((b) => b.textContent?.trim() === name)).toBe(true)
    }
  })

  it('adds, removes, replaces, and reorders plan steps with accessible buttons', () => {
    function Controlled() {
      const [plan, setPlan] = useState<TurnDraftPlan>({
        actor_id: 'player',
        ruleset: '5.5e',
        steps: [
          { kind: 'action', ruleset: '5.5e', action_id: 'attack' },
          { kind: 'move', ruleset: '5.5e', distance_feet: 10 },
        ],
      })
      return <Composer draft="" plan={plan} onPlanChange={setPlan} onDraftChange={() => {}} />
    }
    act(() => root.render(<Controlled />))

    const down = container.querySelector<HTMLButtonElement>('[aria-label="Move step 1 down"]')!
    down.focus()
    expect(document.activeElement).toBe(down)
    act(() => down.click())
    expect(container.querySelector<HTMLInputElement>('[aria-label="Step 1 distance in feet"]')?.value).toBe('10')

    act(() => container.querySelector<HTMLButtonElement>('.plan-editor .button')!.click())
    expect(container.querySelectorAll('.plan-step')).toHaveLength(3)

    const kind = container.querySelector<HTMLSelectElement>('[aria-label="Replace step 1 kind"]')!
    act(() => {
      kind.value = 'save'
      kind.dispatchEvent(new Event('change', { bubbles: true }))
    })
    expect(container.querySelector('[aria-label="Step 1 ability"]')).not.toBeNull()

    const remove = container.querySelector<HTMLButtonElement>('[aria-label="Remove step 3"]')!
    remove.focus()
    act(() => remove.click())
    expect(container.querySelectorAll('.plan-step')).toHaveLength(2)
  })
})
