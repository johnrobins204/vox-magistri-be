// @vitest-environment jsdom
import { act } from 'react'
import { createRoot, type Root } from 'react-dom/client'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import App from './App'
import {
  commitTurnDraft,
  listMessages,
  previewTurnDraft,
  retryCommittedDisplay,
  updateTurnDraft,
} from './lib/api'

vi.mock('./lib/api', () => ({
  createSession: vi.fn(async () => ({ session_id: 's1', capabilities: {} })),
  generateCampaignPrompt: vi.fn(),
  getIntelStatus: vi.fn(async () => ({ model_loaded: true, queue_position: null, estimated_wait_seconds: null })),
  getWorldEntities: vi.fn(async () => ({ entities: [] })),
  listMessages: vi.fn(async () => ({ messages: [] })),
  openSession: vi.fn(),
  updateMessage: vi.fn(),
  startTurnDraft: vi.fn(async () => ({ status: 'started', draft: { draft_id: 'd1', session_id: 's1', revision: 1, lifecycle: 'active', prompt: 'Server draft', plan: { steps: [] }, validation: { valid: true, errors: [], guidance: [] } } })),
  updateTurnDraft: vi.fn(async (_s, _d, r, prompt) => ({ status: 'updated', draft: { draft_id: 'd1', session_id: 's1', revision: r + 1, lifecycle: 'active', prompt, plan: { steps: [] }, validation: { valid: true, errors: [], guidance: [] } } })),
  previewTurnDraft: vi.fn(async () => ({ draft: { draft_id: 'd1', session_id: 's1', revision: 1, lifecycle: 'active', prompt: 'Server draft', plan: { steps: [] }, validation: { valid: true, errors: [], guidance: [] } }, validation: { valid: true, errors: [], guidance: [] }, guidance: [], samples: [] })),
  cancelTurnDraft: vi.fn(async () => ({ status: 'canceled', draft: { draft_id: 'd1', session_id: 's1', revision: 2, lifecycle: 'canceled', prompt: '', plan: { steps: [] }, validation: { valid: true, errors: [], guidance: [] } } })),
  restartTurnDraft: vi.fn(async () => ({ status: 'restarted', draft: { draft_id: 'd2', session_id: 's1', revision: 1, lifecycle: 'active', prompt: '', plan: { steps: [] }, validation: { valid: true, errors: [], guidance: [] } } })),
  commitTurnDraft: vi.fn(async () => ({ status: 'authorized', draft: { draft_id: 'd1', session_id: 's1', revision: 2, lifecycle: 'committed', prompt: '', plan: { steps: [] }, validation: { valid: true, errors: [], guidance: [] } } })),
  retryCommittedDisplay: vi.fn(async () => ({ status: 'success', committed: true, committed_turn: { id: 'c1', session_id: 's1', draft_id: 'd1', revision: 2, identity: 'turn-1', turn: {}, committed_at: '2026-01-01T00:00:00Z' }, action_result: null, action_evidence: [], outcomes: [], narration: { text: 'Recovered narration', meta: {} }, advanced: false, declaration_message_id: 'dm1', reply_message_id: 'rm1', display_error: null, retryable: false, completed_ids: [], rejected_ids: [] })),
}))
vi.mock('./lib/ws', () => ({ openSessionSocket: vi.fn(() => ({ close: vi.fn(), sendUserMessage: vi.fn(), sendRegenerate: vi.fn(), sendStatus: vi.fn(), sendCancel: vi.fn() })) }))
vi.mock('./components/NarrativeLog', () => ({
  NarrativeLog: ({ commitResult, onRetryCommittedDisplay }: { commitResult?: { status?: string; display_error?: string; narration?: { text?: string }; action_evidence?: unknown[] }; onRetryCommittedDisplay?: () => void }) => (
    <div role="log" aria-label="Narrative output">
      Narration
      {commitResult?.narration?.text}
      {commitResult?.display_error}
      {commitResult?.status === 'display_failed' && onRetryCommittedDisplay ? <button onClick={onRetryCommittedDisplay}>Retry display</button> : null}
      {commitResult?.action_evidence?.length ? 'Evidence' : ''}
    </div>
  ),
}))
vi.mock('./components/CharacterPanel', () => ({ CharacterPanel: () => null }))
vi.mock('./components/CharacterCreator', () => ({ CharacterCreator: () => null }))
vi.mock('./components/CombatTracker', () => ({ CombatTracker: () => null }))
vi.mock('./components/CampaignExplorer', () => ({ CampaignExplorer: () => null }))
vi.mock('./components/DiaryModal', () => ({ DiaryModal: () => null }))
vi.mock('./components/FeatureModal', () => ({ FeatureModal: () => null }))
vi.mock('./components/WorldBuilderModal', () => ({ WorldBuilderModal: () => null }))
vi.mock('./components/AboutModel', () => ({ AboutModal: () => null }))
vi.mock('./components/NewCampaignModal', () => ({ NewCampaignModal: () => null }))

describe('App turn lifecycle', () => {
  let container: HTMLDivElement
  let root: Root
  beforeEach(() => { container = document.createElement('div'); document.body.appendChild(container); root = createRoot(container); localStorage.clear() })
  afterEach(() => { act(() => root.unmount()); container.remove(); vi.clearAllMocks() })
  const enter = (textarea: HTMLTextAreaElement, value: string) => {
    const setter = Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype, 'value')?.set
    setter?.call(textarea, value)
    textarea.dispatchEvent(new Event('input', { bubbles: true }))
  }
  it('shows one composer and one narrative zone with server draft', async () => {
    await act(async () => { root.render(<App />) })
    await act(async () => undefined)
    expect(container.querySelectorAll('textarea')).toHaveLength(1)
    expect(container.querySelectorAll('[role="log"]')).toHaveLength(1)
    expect(container.textContent).not.toContain('Free Chat')
    expect(container.textContent).not.toContain('Turn kind')
  })

  it('serializes out-of-order saves and sends typing entered during an in-flight update', async () => {
    const first: { resolve: (value: unknown) => void } = { resolve: () => {} }
    vi.mocked(updateTurnDraft).mockImplementationOnce(() => new Promise((resolve) => { first.resolve = resolve }))
      .mockImplementationOnce(async (_session, _draft, revision, prompt, plan) => ({
        status: 'updated',
        draft: { draft_id: 'd1', session_id: 's1', revision: revision + 1, lifecycle: 'active', prompt: prompt ?? '', plan: plan ?? { steps: [] }, validation: { valid: true, errors: [], guidance: [] } },
      }))
    await act(async () => { root.render(<App />) })
    await act(async () => undefined)
    const textarea = container.querySelector<HTMLTextAreaElement>('textarea[aria-label="Prompt"]')!

    act(() => {
      enter(textarea, 'first local edit')
    })
    act(() => {
      enter(textarea, 'newest local edit')
    })
    expect(updateTurnDraft).toHaveBeenCalledTimes(1)

    await act(async () => {
      first.resolve({
        status: 'updated',
        draft: { draft_id: 'd1', session_id: 's1', revision: 2, lifecycle: 'active', prompt: 'first local edit', plan: { actor_id: 'player', ruleset: '5.5e', steps: [] }, validation: { valid: true, errors: [], guidance: [] } },
      })
      await Promise.resolve()
    })
    expect(updateTurnDraft).toHaveBeenCalledTimes(2)
    expect(vi.mocked(updateTurnDraft).mock.calls[1][2]).toBe(2)
    expect(vi.mocked(updateTurnDraft).mock.calls[1][3]).toBe('newest local edit')
    expect(textarea.value).toBe('newest local edit')
  })

  it('retains stale text for an explicit retry and preview failures', async () => {
    vi.mocked(updateTurnDraft).mockRejectedValueOnce(new Error('stale_revision: draft=d1 revision=1'))
    vi.mocked(previewTurnDraft).mockRejectedValueOnce(new Error('preview unavailable'))
    await act(async () => { root.render(<App />) })
    await act(async () => undefined)
    const textarea = container.querySelector<HTMLTextAreaElement>('textarea[aria-label="Prompt"]')!
    act(() => {
      enter(textarea, 'keep this draft')
    })
    await act(async () => undefined)
    expect(textarea.value).toBe('keep this draft')
    expect(container.textContent).toContain('stale_revision')
    const retry = Array.from(container.querySelectorAll('button')).find((button) => button.textContent === 'Retry save')!
    await act(async () => retry.click())
    await act(async () => undefined)
    expect(updateTurnDraft).toHaveBeenCalledTimes(2)

    const preview = Array.from(container.querySelectorAll('button')).find((button) => button.textContent === 'Preview')!
    await act(async () => preview.click())
    expect(textarea.value).toBe('keep this draft')
    expect(container.textContent).toContain('preview unavailable')
  })

  it('renders typed display failure and retries display without recommitting', async () => {
    vi.mocked(commitTurnDraft).mockResolvedValueOnce({
      status: 'display_failed',
      committed: true,
      committed_turn: { id: 'c1', session_id: 's1', draft_id: 'd1', revision: 2, identity: 'turn-1', turn: {}, committed_at: '2026-01-01T00:00:00Z' },
      action_evidence: [{ step_id: 'attack-1' }],
      outcomes: [{ step_id: 'attack-1' }],
      narration: null,
      advanced: false,
      display_error: 'narrator unavailable',
      retryable: true,
      completed_ids: ['attack-1'],
      rejected_ids: [],
    })
    await act(async () => { root.render(<App />) })
    await act(async () => undefined)
    const textarea = container.querySelector<HTMLTextAreaElement>('textarea[aria-label="Prompt"]')!
    act(() => {
      enter(textarea, 'I attack')
    })
    await act(async () => undefined)
    const commit = Array.from(container.querySelectorAll('button')).find((button) => button.textContent === 'Commit')!
    await act(async () => commit.click())
    await act(async () => undefined)
    expect(container.textContent).toContain('narrator unavailable')
    expect(container.textContent).toContain('Evidence')
    expect(commitTurnDraft).toHaveBeenCalledTimes(1)

    const beforeRetry = vi.mocked(listMessages).mock.calls.length
    const retry = Array.from(container.querySelectorAll('button')).find((button) => button.textContent === 'Retry display')!
    await act(async () => retry.click())
    expect(retryCommittedDisplay).toHaveBeenCalledWith('s1', 'turn-1')
    expect(listMessages).toHaveBeenCalledTimes(beforeRetry + 1)
    expect(commitTurnDraft).toHaveBeenCalledTimes(1)
  })
})
