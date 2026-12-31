// @vitest-environment jsdom
import { act } from 'react'
import { createRoot, type Root } from 'react-dom/client'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import App from './App'
import {
  cancelTurnDraft,
  createSession,
  commitTurnDraft,
  listMessages,
  previewTurnDraft,
  restartTurnDraft,
  startTurnDraft,
  updateTurnDraft,
} from './shared/lib/api'
import { openSessionSocket } from './shared/lib/ws'

vi.mock('./shared/lib/api', () => ({
  createSession: vi.fn(async () => ({ session_id: 's1', capabilities: {} })),
  generateCampaignPrompt: vi.fn(),
  getIntelStatus: vi.fn(async () => ({ model_loaded: true, queue_position: null, estimated_wait_seconds: null })),
  getWorldEntities: vi.fn(async () => ({ entities: [] })),
  listMessages: vi.fn(async () => ({ messages: [] })),
  openSession: vi.fn(),
  updateMessage: vi.fn(),
  getTurnInterviewHistory: vi.fn(async (_sessionId, draftId, revision) => ({
    draft_id: draftId,
    revision,
    messages: [],
  })),
  submitTurnInterview: vi.fn(async (_sessionId, request) => ({
    draft_id: request.draft_id,
    revision: request.revision,
    message_id: "question-1",
    reply_id: "reply-1",
    reply: "You can attempt that.",
    authoritative: false,
  })),
  startTurnDraft: vi.fn(async (_session, prompt = '', plan = { steps: [] }) => ({ status: 'started', draft: { draft_id: 'd1', session_id: 's1', revision: 1, lifecycle: 'active', prompt, plan, validation: { valid: true, errors: [], guidance: [] } } })),
  updateTurnDraft: vi.fn(async (_s, _d, r, prompt) => ({ status: 'updated', draft: { draft_id: 'd1', session_id: 's1', revision: r + 1, lifecycle: 'active', prompt, plan: { steps: [] }, validation: { valid: true, errors: [], guidance: [] } } })),
  previewTurnDraft: vi.fn(async () => ({ draft: { draft_id: 'd1', session_id: 's1', revision: 1, lifecycle: 'active', prompt: 'Server draft', plan: { steps: [] }, validation: { valid: true, errors: [], guidance: [] } }, validation: { valid: true, errors: [], guidance: [] }, guidance: [], samples: [] })),
  cancelTurnDraft: vi.fn(async () => ({ status: 'canceled', draft: { draft_id: 'd1', session_id: 's1', revision: 2, lifecycle: 'canceled', prompt: '', plan: { steps: [] }, validation: { valid: true, errors: [], guidance: [] } } })),
  restartTurnDraft: vi.fn(async () => ({ status: 'restarted', draft: { draft_id: 'd2', session_id: 's1', revision: 1, lifecycle: 'active', prompt: '', plan: { steps: [] }, validation: { valid: true, errors: [], guidance: [] } } })),
  commitTurnDraft: vi.fn(async () => ({ status: 'authorized', draft: { draft_id: 'd1', session_id: 's1', revision: 2, lifecycle: 'committed', prompt: '', plan: { steps: [] }, validation: { valid: true, errors: [], guidance: [] } } })),
}))
vi.mock('./shared/lib/ws', () => ({ openSessionSocket: vi.fn((_session, handlers) => {
  queueMicrotask(() => handlers.onOpen())
  return { handlers, close: vi.fn(), sendUserMessage: vi.fn(), sendRegenerate: vi.fn(), sendStatus: vi.fn(), sendCancel: vi.fn() }
}) }))
vi.mock('./features/character-builder/CharacterPanel', () => ({ CharacterPanel: () => null }))
vi.mock('./features/character-builder/CharacterCreator', () => ({ CharacterCreator: () => null }))
vi.mock('./features/combat', () => ({ CombatTracker: () => null }))
vi.mock('./features/diary-browser', () => ({ DiaryModal: () => null }))
vi.mock('./shared/shell/FeatureModal', () => ({ FeatureModal: () => null }))
vi.mock('./features/world-builder', () => ({ WorldBuilderModal: () => null }))
vi.mock('./shared/shell/AboutModal', () => ({ default: () => null, AboutModal: () => null }))
vi.mock('./features/campaign-browser', async () => {
  const actual = await vi.importActual<typeof import('./features/campaign-browser')>('./features/campaign-browser');
  return { ...actual, CampaignExplorer: () => null, NewCampaignModal: () => null };
})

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
  const startTurnFromComposer = async (container: HTMLDivElement) => {
    const button = Array.from(container.querySelectorAll('button')).find((entry) => entry.textContent === 'Start turn')!
    await act(async () => button.click())
    await act(async () => undefined)
  }
  it('starts in chat mode with no turn-only controls or draft load', async () => {
    await act(async () => { root.render(<App />) })
    await act(async () => undefined)
    expect(container.querySelectorAll('textarea')).toHaveLength(1)
    expect(container.querySelectorAll('[role="tabpanel"]')).toHaveLength(1)
    expect(Array.from(container.querySelectorAll('button')).some((b) => b.textContent === 'Send')).toBe(true)
    expect(Array.from(container.querySelectorAll('button')).some((b) => b.textContent === 'Start turn')).toBe(true)
    expect(Array.from(container.querySelectorAll('button')).some((b) => b.textContent === 'Commit')).toBe(false)
    expect(container.querySelector('.plan-editor')).toBeNull()
    expect(startTurnDraft).not.toHaveBeenCalled()
  })

  it('restores a stored session in chat mode without creating a draft', async () => {
    localStorage.setItem('vox.session_id', 'stored-session')
    await act(async () => { root.render(<App />) })
    await act(async () => undefined)

    expect(createSession).not.toHaveBeenCalled()
    expect(listMessages).toHaveBeenCalledWith('stored-session')
    expect(startTurnDraft).not.toHaveBeenCalled()
    expect(Array.from(container.querySelectorAll('button')).some((b) => b.textContent === 'Send')).toBe(true)
  })

  it('sends plain chat and slash text only through the existing socket', async () => {
    await act(async () => { root.render(<App />) })
    await act(async () => undefined)
    const socket = vi.mocked(openSessionSocket).mock.results[0].value
    const textarea = container.querySelector<HTMLTextAreaElement>('textarea[aria-label="Prompt"]')!
    const send = Array.from(container.querySelectorAll('button')).find((b) => b.textContent === 'Send')!

    act(() => enter(textarea, 'Hello party'))
    await act(async () => send.click())
    await act(async () => socket.handlers.onEvent({ type: 'done', message_id: 'm1' }))
    act(() => enter(textarea, '/roll d20'))
    await act(async () => send.click())

    expect(socket.sendUserMessage).toHaveBeenCalledTimes(2)
    expect(socket.sendUserMessage.mock.calls[0][0]).toBe('Hello party')
    expect(socket.sendUserMessage.mock.calls[1][0]).toBe('/roll d20')
    expect(socket.sendUserMessage.mock.calls[0][1]).toEqual(expect.any(String))
    expect(socket.sendUserMessage.mock.calls[0][2]).toBe(false)
  })

  it('switches transcript projections without recreating or resetting the composer draft', async () => {
    await act(async () => { root.render(<App />) })
    await act(async () => undefined)
    const textarea = container.querySelector<HTMLTextAreaElement>('textarea[aria-label="Prompt"]')!
    act(() => enter(textarea, 'Keep my draft'))
    await startTurnFromComposer(container)

    const beforeMessages = vi.mocked(listMessages).mock.calls.length
    const beforeSockets = vi.mocked(openSessionSocket).mock.calls.length
    const adminTab = Array.from(container.querySelectorAll('[role="tab"]')).find((tab) => tab.textContent === 'Admin Chat')!
    act(() => (adminTab as HTMLButtonElement).click())
    const storyTab = Array.from(container.querySelectorAll('[role="tab"]')).find((tab) => tab.textContent === 'Story/Narrative Chat')!
    act(() => (storyTab as HTMLButtonElement).click())

    expect(container.querySelector<HTMLTextAreaElement>('textarea[aria-label="Prompt"]')).toBe(textarea)
    expect(textarea.value).toBe('Keep my draft')
    expect(container.querySelector('.plan-editor')).not.toBeNull()
    expect(container.textContent).not.toContain('preview unavailable')
    expect(vi.mocked(listMessages)).toHaveBeenCalledTimes(beforeMessages)
    expect(vi.mocked(openSessionSocket)).toHaveBeenCalledTimes(beforeSockets)
  })

  it('adopts one proposed plan and retains exact edits for preview', async () => {
    vi.mocked(startTurnDraft).mockResolvedValueOnce({
      status: 'started',
      draft: {
        draft_id: 'd-guided',
        session_id: 's1',
        revision: 1,
        lifecycle: 'active',
        prompt: 'I approach and attack',
        plan: {
          actor_id: 'hero',
          ruleset: '5.5e',
          steps: [
            { kind: 'move', ruleset: '5.5e', distance_feet: 20 },
            { kind: 'action', ruleset: '5.5e', action_id: 'attack' },
            { kind: 'end-turn', ruleset: '5.5e' },
          ],
        },
        validation: { valid: true, errors: [], guidance: ['Approach, attack, then end the turn.'] },
      },
    })
    vi.mocked(previewTurnDraft).mockResolvedValueOnce({
      draft: {
        draft_id: 'd-guided',
        session_id: 's1',
        revision: 3,
        lifecycle: 'active',
        prompt: 'I approach and attack',
        plan: {
          actor_id: 'hero',
          ruleset: '5.5e',
          steps: [
            { kind: 'move', ruleset: '5.5e', distance_feet: 20 },
            { kind: 'action', ruleset: '5.5e', action_id: 'attack' },
            { kind: 'end-turn', ruleset: '5.5e' },
          ],
        },
        validation: { valid: false, errors: ['Step 2: choose an attack target'], guidance: ['Add a target before preview.'] },
      },
      validation: { valid: false, errors: ['Step 2: choose an attack target'], guidance: ['Add a target before preview.'] },
      guidance: ['Add a target before preview.'],
      samples: [{ disposable: true }],
    })
    await act(async () => { root.render(<App />) })
    await act(async () => undefined)
    let textarea = container.querySelector<HTMLTextAreaElement>('textarea[aria-label="Prompt"]')!
    act(() => enter(textarea, 'I approach and attack'))
    await startTurnFromComposer(container)

    expect(container.querySelectorAll('.composer textarea')).toHaveLength(1)
    expect(container.querySelectorAll('.plan-editor')).toHaveLength(1)
    expect(container.textContent).toContain('Movement — 20 feet')
    expect(container.textContent).toContain('Action — attack')
    expect(container.textContent).toContain('Approach, attack, then end the turn.')

    act(() => enter(textarea, 'I approach and strike exactly'))
    await act(async () => undefined)
    textarea = container.querySelector<HTMLTextAreaElement>('textarea[aria-label="Prompt"]')!
    const preview = Array.from(container.querySelectorAll('button')).find((button) => button.textContent === 'Generate Preview')!
    await act(async () => preview.click())
    await act(async () => undefined)
    expect(textarea.value).toBe('I approach and strike exactly')
    expect(container.textContent).toContain('Step 2: choose an attack target')
    expect(container.textContent).toContain('Turn preview and validation')
  })

  it('starts turn explicitly and isolates active Enter dispatch', async () => {
    await act(async () => { root.render(<App />) })
    await act(async () => undefined)
    const socket = vi.mocked(openSessionSocket).mock.results[0].value
    const textarea = container.querySelector<HTMLTextAreaElement>('textarea[aria-label="Prompt"]')!
    act(() => enter(textarea, 'I draw my sword'))
    await startTurnFromComposer(container)

    expect(startTurnDraft).toHaveBeenCalledWith('s1', 'I draw my sword')
    expect(textarea.value).toBe('I draw my sword')
    expect(Array.from(container.querySelectorAll('button')).some((b) => b.textContent === 'Send')).toBe(false)
    expect(Array.from(container.querySelectorAll('button')).some((b) => b.textContent === 'Commit')).toBe(true)

    act(() => textarea.dispatchEvent(new KeyboardEvent('keydown', { key: 'Enter', bubbles: true, cancelable: true })))
    await act(async () => undefined)
    expect(socket.sendUserMessage).not.toHaveBeenCalled()
    expect(commitTurnDraft).not.toHaveBeenCalled()

    act(() => enter(textarea, '/roll '))
    await act(async () => undefined)
    expect(vi.mocked(updateTurnDraft).mock.calls.at(-1)?.[3]).toBe('/roll ')
  })

  it('commits and restores chat mode without starting another draft', async () => {
    await act(async () => { root.render(<App />) })
    await act(async () => undefined)
    const textarea = container.querySelector<HTMLTextAreaElement>('textarea[aria-label="Prompt"]')!
    act(() => enter(textarea, 'I attack'))
    await startTurnFromComposer(container)

    const commit = Array.from(container.querySelectorAll('button')).find((b) => b.textContent === 'Commit')!
    await act(async () => commit.click())
    await act(async () => undefined)

    expect(commitTurnDraft).toHaveBeenCalledTimes(1)
    expect(startTurnDraft).toHaveBeenCalledTimes(1)
    expect(Array.from(container.querySelectorAll('button')).some((b) => b.textContent === 'Send')).toBe(true)
    expect(Array.from(container.querySelectorAll('button')).some((b) => b.textContent === 'Commit')).toBe(false)
    expect(textarea.value).toBe('')

    const socket = vi.mocked(openSessionSocket).mock.results[0].value
    act(() => enter(textarea, '/narrate the torch flares'))
    const send = Array.from(container.querySelectorAll('button')).find((b) => b.textContent === 'Send')!
    await act(async () => send.click())
    expect(socket.sendUserMessage).toHaveBeenCalledWith(
      '/narrate the torch flares',
      expect.any(String),
      false,
    )
    expect(startTurnDraft).toHaveBeenCalledTimes(1)
  })

  it('cancels to chat, restarts in turn, and retains text on failed commit', async () => {
    await act(async () => { root.render(<App />) })
    await act(async () => undefined)
    let textarea = container.querySelector<HTMLTextAreaElement>('textarea[aria-label="Prompt"]')!
    act(() => enter(textarea, 'Keep this plan'))
    await startTurnFromComposer(container)

    const restart = Array.from(container.querySelectorAll('button')).find((b) => b.textContent === 'Restart')!
    await act(async () => restart.click())
    expect(restartTurnDraft).toHaveBeenCalledTimes(1)
    expect(Array.from(container.querySelectorAll('button')).some((b) => b.textContent === 'Commit')).toBe(true)

    const cancel = Array.from(container.querySelectorAll('button')).find((b) => b.textContent === 'Cancel')!
    await act(async () => cancel.click())
    await act(async () => undefined)
    expect(cancelTurnDraft).toHaveBeenCalledTimes(1)
    expect(Array.from(container.querySelectorAll('button')).some((b) => b.textContent === 'Send')).toBe(true)
  })

  it('keeps turn mode and text when commit or cancel fails', async () => {
    vi.mocked(commitTurnDraft).mockRejectedValueOnce(new Error('commit unavailable'))
    vi.mocked(cancelTurnDraft).mockRejectedValueOnce(new Error('cancel unavailable'))
    await act(async () => { root.render(<App />) })
    await act(async () => undefined)
    const textarea = container.querySelector<HTMLTextAreaElement>('textarea[aria-label="Prompt"]')!
    act(() => enter(textarea, 'Keep my turn'))
    await startTurnFromComposer(container)

    const commit = Array.from(container.querySelectorAll('button')).find((b) => b.textContent === 'Commit')!
    await act(async () => commit.click())
    expect(Array.from(container.querySelectorAll('button')).some((b) => b.textContent === 'Commit')).toBe(true)
    expect(textarea.value).toBe('Keep my turn')
    expect(container.textContent).toContain('commit unavailable')

    const cancel = Array.from(container.querySelectorAll('button')).find((b) => b.textContent === 'Cancel')!
    await act(async () => cancel.click())
    expect(Array.from(container.querySelectorAll('button')).some((b) => b.textContent === 'Commit')).toBe(true)
    expect(textarea.value).toBe('Keep my turn')
    expect(container.textContent).toContain('cancel unavailable')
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
    await startTurnFromComposer(container)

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
    // Discard queued preview responses from earlier lifecycle tests.
    vi.mocked(previewTurnDraft).mockReset()
    vi.mocked(previewTurnDraft).mockRejectedValueOnce(new Error('preview unavailable'))
    await act(async () => { root.render(<App />) })
    await act(async () => undefined)
    const textarea = container.querySelector<HTMLTextAreaElement>('textarea[aria-label="Prompt"]')!
    await startTurnFromComposer(container)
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
    expect(startTurnDraft).toHaveBeenCalledTimes(1)

    const preview = Array.from(container.querySelectorAll('button')).find((button) => button.textContent === 'Generate Preview')!
    await act(async () => preview.click())
    expect(textarea.value).toBe('keep this draft')
    expect(container.textContent).toContain('preview unavailable')
  })

  it('shows commit display failure on Admin without retry or recommit controls', async () => {
    vi.mocked(commitTurnDraft).mockReset().mockResolvedValueOnce({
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
    await startTurnFromComposer(container)
    act(() => {
      enter(textarea, 'I attack')
    })
    await act(async () => undefined)
    const commit = Array.from(container.querySelectorAll('button')).find((button) => button.textContent === 'Commit')!
    await act(async () => commit.click())
    await act(async () => undefined)
    const adminTab = Array.from(container.querySelectorAll('[role="tab"]')).find((tab) => tab.textContent === 'Admin Chat')!
    expect(adminTab.getAttribute('aria-selected')).toBe('true')
    expect(container.textContent).toContain('narrator unavailable')
    expect(container.textContent).toContain('Action evidence')
    expect(commitTurnDraft).toHaveBeenCalledTimes(1)
    expect(Array.from(container.querySelectorAll('button')).some((button) => button.textContent === 'Send')).toBe(true)
    expect(Array.from(container.querySelectorAll('button')).some((button) => button.textContent === 'Retry display')).toBe(false)
    expect(commitTurnDraft).toHaveBeenCalledTimes(1)
  })

  it('commits once and requests exactly one explicit narration for the committed identity', async () => {
    vi.mocked(commitTurnDraft).mockReset().mockResolvedValueOnce({
      status: 'success',
      committed: true,
      committed_turn: { id: 'c-post', session_id: 's1', draft_id: 'd1', revision: 2, identity: 'turn-post', turn: {}, committed_at: '2026-01-01T00:00:00Z' },
      action_evidence: [],
      outcomes: [],
      narration: null,
      advanced: false,
      retryable: false,
      completed_ids: [],
      rejected_ids: [],
    })
    await act(async () => { root.render(<App />) })
    await act(async () => undefined)
    const socket = vi.mocked(openSessionSocket).mock.results[0].value
    const textarea = container.querySelector<HTMLTextAreaElement>('textarea[aria-label="Prompt"]')!
    act(() => enter(textarea, 'I advance'))
    await startTurnFromComposer(container)
    const commit = Array.from(container.querySelectorAll('button')).find((button) => button.textContent === 'Commit')!
    await act(async () => commit.click())
    await act(async () => commit.click())
    await act(async () => undefined)

    expect(commitTurnDraft).toHaveBeenCalledTimes(1)
    expect(socket.sendUserMessage).toHaveBeenCalledTimes(1)
    expect(socket.sendUserMessage).toHaveBeenCalledWith('/narrate last-turn', expect.any(String), false)
    expect(Array.from(container.querySelectorAll('button')).some((button) => button.textContent === 'Send')).toBe(true)
  })

  it('does not replay commit or narration across repeated socket events or remount', async () => {
    vi.mocked(commitTurnDraft).mockReset().mockResolvedValueOnce({
      status: 'success',
      committed: true,
      committed_turn: { id: 'c-replay', session_id: 's1', draft_id: 'd1', revision: 2, identity: 'turn-replay', turn: {}, committed_at: '2026-01-01T00:00:00Z' },
      action_evidence: [],
      outcomes: [],
      narration: null,
      advanced: false,
      retryable: false,
      completed_ids: [],
      rejected_ids: [],
    })
    await act(async () => { root.render(<App />) })
    await act(async () => undefined)
    const socket = vi.mocked(openSessionSocket).mock.results[0].value
    const textarea = container.querySelector<HTMLTextAreaElement>('textarea[aria-label="Prompt"]')!
    act(() => enter(textarea, 'I hold'))
    await startTurnFromComposer(container)
    const commit = Array.from(container.querySelectorAll('button')).find((button) => button.textContent === 'Commit')!
    await act(async () => commit.click())
    await act(async () => socket.handlers.onEvent({ type: 'done', message_id: 'n1' }))
    await act(async () => socket.handlers.onEvent({ type: 'done', message_id: 'n1' }))
    await act(async () => socket.handlers.onEvent({ type: 'error', message_id: 'n1', message: 'repeat replay' }))

    act(() => root.unmount())
    root = createRoot(container)
    await act(async () => { root.render(<App />) })
    await act(async () => undefined)
    await act(async () => undefined)

    expect(commitTurnDraft).toHaveBeenCalledTimes(1)
    expect(socket.sendUserMessage).toHaveBeenCalledTimes(1)
    expect(socket.sendUserMessage).toHaveBeenCalledWith('/narrate last-turn', expect.any(String), false)
  })

  it('offers Retry narration and sends only the slash command', async () => {
    vi.mocked(commitTurnDraft).mockReset().mockResolvedValueOnce({
      status: 'display_failed',
      committed: true,
      committed_turn: { id: 'c-retry', session_id: 's1', draft_id: 'd1', revision: 2, identity: 'turn-retry', turn: {}, committed_at: '2026-01-01T00:00:00Z' },
      action_evidence: [],
      outcomes: [],
      narration: null,
      advanced: false,
      display_error: 'narration unavailable',
      retryable: true,
      completed_ids: [],
      rejected_ids: [],
    })
    await act(async () => { root.render(<App />) })
    await act(async () => undefined)
    const socket = vi.mocked(openSessionSocket).mock.results[0].value
    const textarea = container.querySelector<HTMLTextAreaElement>('textarea[aria-label="Prompt"]')!
    act(() => enter(textarea, 'I wait'))
    await startTurnFromComposer(container)
    const commit = Array.from(container.querySelectorAll('button')).find((button) => button.textContent === 'Commit')!
    await act(async () => commit.click())
    await act(async () => undefined)
    const retry = Array.from(container.querySelectorAll('button')).find((button) => button.textContent === 'Retry narration')!
    await act(async () => retry.click())

    expect(socket.sendUserMessage).toHaveBeenCalledWith('/narrate last-turn', expect.any(String), false)
    expect(commitTurnDraft).toHaveBeenCalledTimes(1)
    expect(startTurnDraft).toHaveBeenCalledTimes(1)
  })
})
