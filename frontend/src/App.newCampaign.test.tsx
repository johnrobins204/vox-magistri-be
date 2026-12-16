// @vitest-environment jsdom
import { act } from 'react'
import { createRoot, type Root } from 'react-dom/client'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import type { Message } from './types'
import App from './App'
import { createSession, generateCampaignPrompt, listMessages, openSession } from './shared/lib/api'
import { newCharacter } from './shared/lib/character'

vi.mock('./shared/lib/api', () => ({
  createSession: vi.fn(),
  generateCampaignPrompt: vi.fn(),
  getIntelStatus: vi.fn(async () => ({
    model_loaded: true,
    queue_position: null,
    estimated_wait_seconds: null,
  })),
  getWorldEntities: vi.fn(async () => ({ entities: [] })),
  listMessages: vi.fn(),
  openSession: vi.fn(),
  updateMessage: vi.fn(),
  startTurnDraft: vi.fn(async (_sessionId: string) => ({
    status: 'started',
    draft: { draft_id: 'draft-1', session_id: _sessionId, revision: 1, lifecycle: 'active', prompt: '', plan: { steps: [] }, validation: { valid: true, errors: [], guidance: [] } },
  })),
  updateTurnDraft: vi.fn(),
  previewTurnDraft: vi.fn(),
  cancelTurnDraft: vi.fn(),
  restartTurnDraft: vi.fn(),
  commitTurnDraft: vi.fn(),
}))

vi.mock('./shared/lib/ws', () => ({
  openSessionSocket: vi.fn(() => ({
    close: vi.fn(),
    sendUserMessage: vi.fn(),
    sendRegenerate: vi.fn(),
    sendStatus: vi.fn(),
    sendCancel: vi.fn(),
  })),
}))

vi.mock('./features/session/NarrativeLog', () => ({
  NarrativeLog: ({ messages }: { messages: Message[] }) => (
    <div className="thread-log">{messages.map((message) => <span key={message.id}>{message.content}</span>)}</div>
  ),
}))
vi.mock('./features/session/Composer', () => ({
  Composer: ({ draft, onDraftChange }: { draft: string; onDraftChange: (value: string) => void }) => (
    <textarea aria-label="Campaign workspace draft" value={draft} onChange={(event) => onDraftChange(event.target.value)} />
  ),
}))
vi.mock('./features/character-builder/CharacterPanel', () => ({ CharacterPanel: () => null }))
vi.mock('./features/character-builder/CharacterCreator', () => ({ CharacterCreator: () => null }))
vi.mock('./features/combat', () => ({ CombatTracker: () => null }))
vi.mock('./features/campaign-browser', async () => {
  const actual = await vi.importActual<typeof import('./features/campaign-browser')>('./features/campaign-browser');
  return { ...actual, CampaignExplorer: () => null };
})
vi.mock('./features/diary-browser', () => ({ DiaryModal: () => null }))
vi.mock('./shared/shell/FeatureModal', () => ({ FeatureModal: () => null }))
vi.mock('./features/world-builder', () => ({ WorldBuilderModal: () => null }))
vi.mock('./shared/shell/AboutModal', () => ({ default: () => null, AboutModal: () => null }))

const oldMessage: Message = {
  id: 'old-message',
  client_message_id: null,
  role: 'assistant',
  content: 'Old tale',
  status: 'completed',
  canon: true,
  meta: null,
  created_at: '2026-01-01T00:00:00Z',
  updated_at: '2026-01-01T00:00:00Z',
}

function setTextareaValue(textarea: HTMLTextAreaElement, value: string) {
  const setter = Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype, 'value')?.set
  setter?.call(textarea, value)
  textarea.dispatchEvent(new Event('input', { bubbles: true }))
}

async function openMenu(container: HTMLDivElement) {
  container.querySelector<HTMLButtonElement>('.menu-trigger')?.click()
  await act(async () => undefined)
  Array.from(container.querySelectorAll<HTMLButtonElement>('[role="menuitem"]'))
    .find((button) => button.textContent?.includes('New Campaign') || button.textContent?.includes('New Tale'))
    ?.click()
  await act(async () => undefined)
}

describe('App new campaign integration', () => {
  let container: HTMLDivElement
  let root: Root

  beforeEach(() => {
    container = document.createElement('div')
    document.body.appendChild(container)
    root = createRoot(container)
    localStorage.clear()
    vi.clearAllMocks()
    localStorage.setItem('vox.session_id', 'session-old')
    vi.mocked(listMessages).mockImplementation(async (id: string) => ({
      messages: id === 'session-old' ? [oldMessage] : [{
        ...oldMessage,
        id: 'opening-message',
        content: 'Opening narration',
      }],
    }))
  })

  afterEach(() => {
    act(() => root.unmount())
    container.remove()
  })

  it('opens from the existing menu only and makes no create/open request until Start', async () => {
    vi.mocked(createSession).mockResolvedValue({ session_id: 'session-new', capabilities: {} })
    vi.mocked(openSession).mockResolvedValue({ id: 'opening', role: 'assistant', content: 'Opening', status: 'completed', meta: {} })
    await act(async () => { root.render(<App />) })

    await openMenu(container)
    expect(container.querySelector('[role="dialog"]')).not.toBeNull()
    expect(container.textContent).toContain('New Campaign')
    expect(createSession).not.toHaveBeenCalled()
    expect(openSession).not.toHaveBeenCalled()
  })

  it('waits atomically, switches once, preserves draft, and commits the hero', async () => {
    vi.mocked(createSession).mockResolvedValue({ session_id: 'session-new', capabilities: {} })
    vi.mocked(openSession).mockResolvedValue({ id: 'opening', role: 'assistant', content: 'Opening', status: 'completed', meta: {} })
    vi.mocked(generateCampaignPrompt).mockResolvedValue({ prompt: 'Generated tale' })
    await act(async () => { root.render(<App />) })

    const workspace = container.querySelector<HTMLTextAreaElement>('[aria-label="Campaign workspace draft"]')!
    setTextareaValue(workspace, 'Keep this draft')
    await openMenu(container)
    const prompt = container.querySelector<HTMLTextAreaElement>('[aria-label="Campaign prompt"]')!
    setTextareaValue(prompt, 'A fresh campaign')

    await act(async () => {
      container.querySelector<HTMLButtonElement>('button[type="submit"]')?.click()
    })

    expect(createSession).toHaveBeenCalledTimes(1)
    expect(openSession).toHaveBeenCalledWith('session-new')
    expect(container.textContent).toContain('Opening narration')
    expect(container.querySelector('[role="dialog"]')).toBeNull()
    expect(localStorage.getItem('vox.session_id')).toBe('session-new')
    expect(container.querySelector<HTMLTextAreaElement>('[aria-label="Campaign workspace draft"]')?.value).toBe('Keep this draft')
  })

  it('sends the exact canonical active character on bootstrap and new campaign creation', async () => {
    const hero = {
      ...newCharacter(),
      id: 'canonical-hero',
      identity: { ...newCharacter().identity, name: 'Canonical Hero' },
      notes: 'retain unrelated fields',
    }
    localStorage.setItem('vox.characters', JSON.stringify([hero]))
    localStorage.setItem('vox.active_character', hero.id)
    localStorage.removeItem('vox.session_id')
    vi.mocked(createSession)
      .mockResolvedValueOnce({ session_id: 'session-bootstrap', capabilities: {} })
      .mockResolvedValueOnce({ session_id: 'session-new', capabilities: {} })
    vi.mocked(openSession).mockResolvedValue({
      id: 'opening',
      role: 'assistant',
      content: 'Opening',
      status: 'completed',
      meta: {},
    })

    await act(async () => { root.render(<App />) })
    await act(async () => undefined)

    expect(vi.mocked(createSession).mock.calls[0]).toEqual([hero])
    await openMenu(container)
    const prompt = container.querySelector<HTMLTextAreaElement>('[aria-label="Campaign prompt"]')!
    setTextareaValue(prompt, 'Canonical campaign')
    await act(async () => {
      container.querySelector<HTMLButtonElement>('button[type="submit"]')?.click()
    })

    expect(vi.mocked(createSession).mock.calls[1]).toEqual([
      hero,
      { prompt: 'Canonical campaign', selected_entity_ids: [] },
    ])
    expect(JSON.parse(localStorage.getItem('vox.characters')!)).toEqual([hero])
  })

  it('never sends a placeholder or missing active record to session creation', async () => {
    localStorage.removeItem('vox.session_id')
    localStorage.setItem('vox.characters', JSON.stringify([]))
    localStorage.setItem('vox.active_character', 'missing')
    vi.mocked(createSession).mockResolvedValue({ session_id: 'session-empty', capabilities: {} })

    await act(async () => { root.render(<App />) })
    await act(async () => undefined)

    expect(vi.mocked(createSession).mock.calls[0]).toEqual([null])
  })

  it('retains old state and modal draft on create/open/list failure and retries opening without create', async () => {
    vi.mocked(createSession).mockResolvedValue({ session_id: 'session-new', capabilities: {} })
    vi.mocked(openSession)
      .mockRejectedValueOnce(new Error('Opening unavailable'))
      .mockResolvedValueOnce({ id: 'opening', role: 'assistant', content: 'Opening', status: 'completed', meta: {} })
    await act(async () => { root.render(<App />) })

    const workspace = container.querySelector<HTMLTextAreaElement>('[aria-label="Campaign workspace draft"]')!
    setTextareaValue(workspace, 'Do not lose me')
    await openMenu(container)
    const prompt = container.querySelector<HTMLTextAreaElement>('[aria-label="Campaign prompt"]')!
    setTextareaValue(prompt, 'My custom campaign')

    await act(async () => {
      container.querySelector<HTMLButtonElement>('button[type="submit"]')?.click()
    })
    expect(createSession).toHaveBeenCalledTimes(1)
    expect(container.textContent).toContain('Old tale')
    expect(container.textContent).toContain('Opening unavailable')
    expect(container.querySelector<HTMLTextAreaElement>('[aria-label="Campaign prompt"]')?.value).toBe('My custom campaign')
    expect(localStorage.getItem('vox.session_id')).toBe('session-old')
    expect(container.querySelector<HTMLTextAreaElement>('[aria-label="Campaign workspace draft"]')?.value).toBe('Do not lose me')

    await act(async () => {
      container.querySelector<HTMLButtonElement>('button[aria-label="Close"]')?.click()
    })
    await openMenu(container)

    await act(async () => {
      container.querySelector<HTMLButtonElement>('button[type="submit"]')?.click()
      container.querySelector<HTMLButtonElement>('button[type="submit"]')?.click()
    })
    expect(createSession).toHaveBeenCalledTimes(1)
    expect(openSession).toHaveBeenCalledTimes(2)
    expect(localStorage.getItem('vox.session_id')).toBe('session-new')
  })

  it('guards rapid double-submit and creates no pending id after create failure', async () => {
    vi.mocked(createSession).mockRejectedValue(new Error('Create unavailable'))
    await act(async () => { root.render(<App />) })
    await openMenu(container)
    const prompt = container.querySelector<HTMLTextAreaElement>('[aria-label="Campaign prompt"]')!
    setTextareaValue(prompt, 'A fresh campaign')

    const start = container.querySelector<HTMLButtonElement>('button[type="submit"]')!
    await act(async () => {
      start.click()
      start.click()
    })
    expect(createSession).toHaveBeenCalledTimes(1)
    expect(container.textContent).toContain('Create unavailable')
    expect(container.querySelector('[role="dialog"]')).not.toBeNull()
  })
})
