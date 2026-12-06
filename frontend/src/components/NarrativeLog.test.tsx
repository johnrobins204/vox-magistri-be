// @vitest-environment jsdom
import { act } from 'react'
import { createRoot, type Root } from 'react-dom/client'
import { afterEach, describe, expect, it, vi } from 'vitest'
import { NarrativeLog } from './NarrativeLog'
import type { Message } from '../types'

describe('NarrativeLog action evidence', () => {
  let container: HTMLDivElement
  let root: Root
  afterEach(() => { if (root) act(() => root.unmount()); container?.remove() })

  it('renders narration once and optional evidence in a disclosure', () => {
    container = document.createElement('div')
    document.body.appendChild(container)
    root = createRoot(container)
    const user: Message = {
      id: 'm1', client_message_id: null, role: 'user', content: 'I open the gate',
      status: 'completed', canon: true, meta: null,
      created_at: '2026-01-01T00:00:00Z', updated_at: '2026-01-01T00:00:00Z',
    }
    const message: Message = {
      id: 'm2', client_message_id: null, role: 'assistant', content: 'The gate opens',
      status: 'completed', canon: true, meta: { raw_result: { rolled: 18 } },
      created_at: '2026-01-01T00:00:00Z', updated_at: '2026-01-01T00:00:00Z',
    }
    act(() => root.render(<NarrativeLog messages={[user, message]} entities={[]} isSending={false} narrativeOnly={false} onToggleCanon={() => {}} onEdit={() => {}} onRegenerate={() => {}} />))
    expect(container.textContent).toContain('The gate opens')
    expect(container.querySelector('details.action-evidence')).not.toBeNull()
  })

  it('renders typed commit narration and evidence without duplicating a saved reply', () => {
    container = document.createElement('div')
    document.body.appendChild(container)
    root = createRoot(container)
    const result = {
      status: 'success' as const,
      committed: true as const,
      committed_turn: { id: 'c1', session_id: 's1', draft_id: 'd1', revision: 2, identity: 'turn-1', turn: {}, committed_at: '2026-01-01T00:00:00Z' },
      action_evidence: [{ step_id: 'step-1', result: { total: 18 } }],
      outcomes: [],
      narration: { text: 'The blade lands.' },
      advanced: false,
      reply_message_id: 'missing-reply',
      retryable: false,
      completed_ids: ['step-1'],
      rejected_ids: [],
    }
    act(() => root.render(<NarrativeLog messages={[]} entities={[]} isSending={false} narrativeOnly={false} commitResult={result} onToggleCanon={() => {}} onEdit={() => {}} onRegenerate={() => {}} />))
    expect(container.textContent).toContain('The blade lands.')
    expect(container.querySelector('details.action-evidence')?.textContent).toContain('step-1')
  })

  it('shows a retryable display failure without offering another commit', () => {
    container = document.createElement('div')
    document.body.appendChild(container)
    root = createRoot(container)
    const retry = vi.fn()
    act(() => root.render(
      <NarrativeLog
        messages={[]}
        entities={[]}
        isSending={false}
        narrativeOnly={false}
        commitResult={{
          status: 'display_failed',
          committed: true,
          committed_turn: { id: 'c1', session_id: 's1', draft_id: 'd1', revision: 2, identity: 'turn-1', turn: {}, committed_at: '2026-01-01T00:00:00Z' },
          action_evidence: [{ step_id: 'step-1' }],
          outcomes: [],
          narration: null,
          advanced: false,
          display_error: 'narrator unavailable',
          retryable: true,
          completed_ids: ['step-1'],
          rejected_ids: [],
        }}
        onRetryCommittedDisplay={retry}
        onToggleCanon={() => {}}
        onEdit={() => {}}
        onRegenerate={() => {}}
      />,
    ))
    expect(container.textContent).toContain('The turn is committed')
    const button = Array.from(container.querySelectorAll('button')).find((item) => item.textContent === 'Retry display')
    expect(button).not.toBeUndefined()
    act(() => button!.click())
    expect(retry).toHaveBeenCalledOnce()
    expect(container.textContent).not.toContain('Commit')
  })
})
