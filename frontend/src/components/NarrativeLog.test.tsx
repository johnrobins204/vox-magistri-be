// @vitest-environment jsdom
import { act } from 'react'
import { createRoot, type Root } from 'react-dom/client'
import { afterEach, describe, expect, it } from 'vitest'
import { NarrativeLog } from './NarrativeLog'
import type { Message } from '../types'

describe('NarrativeLog action evidence', () => {
  let container: HTMLDivElement
  let root: Root
  afterEach(() => { if (root) act(() => root.unmount()); container?.remove() })

  it('renders Admin Chat and Story/Narrative Chat tabs from the same ordered history', () => {
    container = document.createElement('div')
    document.body.appendChild(container)
    root = createRoot(container)
    const story: Message = {
      id: 'm1', client_message_id: null, role: 'assistant', content: 'The gate opens',
      status: 'completed', canon: true, meta: null,
      created_at: '2026-01-01T00:00:00Z', updated_at: '2026-01-01T00:00:00Z',
    }
    const admin: Message = {
      id: 'm2', client_message_id: null, role: 'assistant', content: '/roll d20: 18',
      status: 'completed', canon: true, meta: { kind: 'admin', tool: 'roll' },
      created_at: '2026-01-01T00:00:00Z', updated_at: '2026-01-01T00:00:00Z',
    }
    act(() => root.render(<NarrativeLog messages={[story, admin]} entities={[]} isSending={false} onToggleCanon={() => {}} onEdit={() => {}} onRegenerate={() => {}} />))
    const tabs = container.querySelectorAll('[role="tab"]')
    expect(tabs).toHaveLength(2)
    expect(tabs[0].getAttribute('aria-selected')).toBe('true')
    expect(container.textContent).toContain('The gate opens')
    expect(container.textContent).not.toContain('/roll d20')

    act(() => (tabs[1] as HTMLButtonElement).click())
    expect(tabs[1].getAttribute('aria-selected')).toBe('true')
    expect(container.textContent).not.toContain('The gate opens')
    expect(container.textContent).toContain('/roll d20')
  })

  it('keeps Story free of every admin row and renders correction controls only in valid projections', () => {
    container = document.createElement('div')
    document.body.appendChild(container)
    root = createRoot(container)
    const rows: Message[] = [
      { id: 'n', client_message_id: null, role: 'assistant', content: 'Narrative prose', status: 'completed', canon: true, meta: null, created_at: '2026-01-01T00:00:01Z', updated_at: '2026-01-01T00:00:01Z' },
      { id: 'o', client_message_id: null, role: 'assistant', content: 'Out of character', status: 'completed', canon: true, meta: { kind: 'admin' }, created_at: '2026-01-01T00:00:02Z', updated_at: '2026-01-01T00:00:02Z' },
      { id: 'i', client_message_id: null, role: 'user', content: 'Interview prompt', status: 'completed', canon: true, meta: { kind: 'admin' }, created_at: '2026-01-01T00:00:03Z', updated_at: '2026-01-01T00:00:03Z' },
      { id: 'r', client_message_id: null, role: 'assistant', content: 'Recovery receipt', status: 'completed', canon: true, meta: { kind: 'admin', error: 'recoverable' }, created_at: '2026-01-01T00:00:04Z', updated_at: '2026-01-01T00:00:04Z' },
    ]
    act(() => root.render(<NarrativeLog messages={rows} entities={[]} isSending={false} onToggleCanon={() => {}} onEdit={() => {}} onRegenerate={() => {}} />))
    expect(container.textContent).toContain('Narrative prose')
    expect(container.textContent).not.toContain('Out of character')
    expect(container.textContent).not.toContain('Interview prompt')
    expect(container.textContent).not.toContain('Recovery receipt')
    const adminTab = Array.from(container.querySelectorAll('[role="tab"]')).find((tab) => tab.textContent === 'Admin Chat')!
    act(() => (adminTab as HTMLButtonElement).click())
    expect(container.textContent).not.toContain('Narrative prose')
    expect(container.textContent).toContain('Out of character')
    expect(container.textContent).toContain('Interview prompt')
    expect(container.textContent).toContain('Recovery receipt')
  })
})
