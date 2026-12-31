// @vitest-environment jsdom
import { act, useState } from 'react'
import { createRoot, type Root } from 'react-dom/client'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import { Composer } from './Composer'
import type { TurnDraftPlan } from '../../shared/lib/api'
import { getTools } from '../../shared/lib/api'

vi.mock('../../shared/lib/api', async () => {
  const actual = await vi.importActual<typeof import('../../shared/lib/api')>('../../shared/lib/api')
  return { ...actual, getTools: vi.fn() }
})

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
      <Composer mode="turn" draft="" onDraftChange={() => {}} onPreview={() => {}} onCommit={() => {}} onCancel={() => {}} onRestart={() => {}} />
    ))
    expect(container.querySelectorAll('textarea')).toHaveLength(1)
    expect(container.querySelector('[aria-label="Prompt"]')).not.toBeNull()
    for (const name of ['Generate Preview', 'Commit', 'Cancel', 'Restart']) {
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
      return <Composer mode="turn" draft="" plan={plan} onPlanChange={setPlan} onDraftChange={() => {}} />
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

  it('renders the chat control matrix without turn-only controls', () => {
    act(() => root.render(
      <Composer mode="chat" draft="Hello" onDraftChange={() => {}} onSubmit={() => {}} onStart={() => {}} />
    ))
    const names = Array.from(container.querySelectorAll('button')).map((button) => button.textContent?.trim())
    expect(names).toContain('Send')
    expect(names).toContain('Start turn')
    expect(names).not.toContain('Preview')
    expect(names).not.toContain('Commit')
    expect(container.querySelector('.plan-editor')).toBeNull()
  })

  it('shows understandable ordered-step labels and step-specific preview errors', () => {
    const plan: TurnDraftPlan = {
      actor_id: 'hero',
      ruleset: '5.5e',
      steps: [
        { kind: 'action', ruleset: '5.5e', action_id: 'attack' },
        { kind: 'bonus', ruleset: '5.5e', action_id: 'hide' },
        { kind: 'move', ruleset: '5.5e', distance_feet: 20 },
        { kind: 'end-turn', ruleset: '5.5e' },
      ],
    }
    act(() => root.render(
      <Composer
        mode="turn"
        draft="I approach and attack"
        onDraftChange={() => {}}
        plan={plan}
        preview={{
          draft: {
            draft_id: 'draft-preview-test',
            session_id: 'session-preview-test',
            revision: 1,
            lifecycle: 'active',
            prompt: 'I approach and attack',
            plan,
            validation: {
              valid: false,
              errors: ['Step 2: Choose a valid bonus action'],
              guidance: ['Attack and then end the turn.'],
            },
          },
          validation: { valid: false, errors: ['Step 2: Choose a valid bonus action'], guidance: ['Attack and then end the turn.'] },
          guidance: ['Attack and then end the turn.'],
          samples: [{ sample: 'disposable' }],
        }}
        onPreview={() => {}}
        onCommit={() => {}}
      />
    ))

    expect(container.textContent).toContain('Action — attack')
    expect(container.textContent).toContain('Bonus action — hide')
    expect(container.textContent).toContain('Movement — 20 feet')
    expect(container.textContent).toContain('End turn')
    expect(container.textContent).toContain('Step 2: Choose a valid bonus action')
    expect(container.textContent).toContain('Attack and then end the turn.')
    expect(container.textContent).toContain('Turn preview and validation')
  })

  it('keeps turn controls disabled during an in-flight locked action', () => {
    act(() => root.render(
      <Composer
        mode="turn"
        draft="I attack"
        onDraftChange={() => {}}
        onPreview={() => {}}
        onCommit={() => {}}
        onCancel={() => {}}
        onRestart={() => {}}
        canSend
        inFlight
        commitLocked
      />
    ))

    for (const name of ['Generate Preview', 'Commit', 'Cancel', 'Restart']) {
      const button = Array.from(container.querySelectorAll('button')).find(
        (entry) => entry.textContent === name,
      )
      expect(button?.disabled).toBe(true)
    }
  })
})

describe('Composer slash picker Space selection', () => {
  let container: HTMLDivElement
  let root: Root

  beforeEach(() => {
    container = document.createElement('div')
    document.body.appendChild(container)
    root = createRoot(container)
    vi.mocked(getTools).mockResolvedValue([
      { name: 'roll', module: null, description: 'Roll dice' },
      { name: 'narrate', module: null, description: 'Narrate' },
    ])
  })

  afterEach(() => { act(() => root.unmount()); container.remove(); vi.restoreAllMocks() })

  it('T-1 selects the active match on Space with a canonical draft and no submit', async () => {
    const onSubmit = vi.fn()

    function Controlled() {
      const [draft, setDraft] = useState('/ro')
      return <Composer mode="chat" draft={draft} onDraftChange={setDraft} onSubmit={onSubmit} />
    }

    await act(async () => {
      root.render(<Controlled />)
      await Promise.resolve()
    })

    const textarea = container.querySelector<HTMLTextAreaElement>('[aria-label="Prompt"]')!
    expect(container.querySelector('#slash-picker')).not.toBeNull()
    textarea.focus()

    const space = new KeyboardEvent('keydown', { key: ' ', bubbles: true, cancelable: true })
    act(() => textarea.dispatchEvent(space))

    expect(space.defaultPrevented).toBe(true)
    expect(textarea.value).toBe('/roll ')
    expect(container.querySelector('#slash-picker')).toBeNull()
    expect(textarea.getAttribute('aria-expanded')).toBe('false')
    expect(onSubmit).not.toHaveBeenCalled()

    const send = container.querySelector<HTMLButtonElement>('button[type="submit"]')
    act(() => send?.click())
    expect(onSubmit).toHaveBeenCalledTimes(1)
  })

  it('T-2 keeps focus and a collapsed caret at the end for subsequent arguments', async () => {
    function Controlled() {
      const [draft, setDraft] = useState('/ro')
      return <Composer mode="chat" draft={draft} onDraftChange={setDraft} />
    }

    await act(async () => {
      root.render(<Controlled />)
      await Promise.resolve()
    })

    const textarea = container.querySelector<HTMLTextAreaElement>('[aria-label="Prompt"]')!
    textarea.focus()
    act(() => textarea.dispatchEvent(new KeyboardEvent('keydown', {
      key: ' ',
      bubbles: true,
      cancelable: true,
    })))

    expect(document.activeElement).toBe(textarea)
    expect(textarea.selectionStart).toBe('/roll '.length)
    expect(textarea.selectionEnd).toBe('/roll '.length)

    act(() => {
      textarea.setRangeText('d20', textarea.selectionStart, textarea.selectionEnd, 'end')
      textarea.dispatchEvent(new Event('input', { bubbles: true }))
    })

    expect(textarea.value).toBe('/roll d20')
  })

  it('T-3 preserves ordinary Space behavior when closed or Escape-dismissed', async () => {
    const onSubmit = vi.fn()

    function ControlledClosed() {
      const [draft, setDraft] = useState('/roll d20')
      return <Composer mode="chat" draft={draft} onDraftChange={setDraft} onSubmit={onSubmit} />
    }

    await act(async () => root.render(<ControlledClosed />))
    const closedTextarea = container.querySelector<HTMLTextAreaElement>('[aria-label="Prompt"]')!
    const closedSpace = new KeyboardEvent('keydown', { key: ' ', bubbles: true, cancelable: true })
    act(() => closedTextarea.dispatchEvent(closedSpace))
    expect(closedSpace.defaultPrevented).toBe(false)
    expect(onSubmit).not.toHaveBeenCalled()

    function ControlledDismissed() {
      const [draft, setDraft] = useState('/ro')
      return <Composer mode="chat" draft={draft} onDraftChange={setDraft} onSubmit={onSubmit} />
    }

    await act(async () => {
      root.render(<ControlledDismissed />)
      await Promise.resolve()
    })
    const dismissedTextarea = container.querySelector<HTMLTextAreaElement>('[aria-label="Prompt"]')!
    act(() => dismissedTextarea.dispatchEvent(new KeyboardEvent('keydown', {
      key: 'Escape',
      bubbles: true,
      cancelable: true,
    })))
    expect(container.querySelector('#slash-picker')).toBeNull()

    const dismissedSpace = new KeyboardEvent('keydown', { key: ' ', bubbles: true, cancelable: true })
    act(() => dismissedTextarea.dispatchEvent(dismissedSpace))
    expect(dismissedSpace.defaultPrevented).toBe(false)
    expect(onSubmit).not.toHaveBeenCalled()
  })

  it('does not request or render slash tools in turn mode', async () => {
    vi.mocked(getTools).mockClear()
    function Controlled() {
      const [draft, setDraft] = useState('/ro')
      return <Composer mode="turn" draft={draft} onDraftChange={setDraft} onCommit={() => {}} />
    }
    await act(async () => root.render(<Controlled />))
    expect(container.querySelector('#slash-picker')).toBeNull()
    expect(getTools).not.toHaveBeenCalled()
  })
})
