// @vitest-environment jsdom
import { afterEach, describe, expect, it, vi } from 'vitest'
import {
  cancelTurnDraft,
  commitTurnDraft,
  createSession,
  getIntelStatus,
  getTools,
  previewTurnDraft,
  restartTurnDraft,
  startTurnDraft,
  updateTurnDraft,
  type TurnDraftPlan,
} from './api'

afterEach(() => vi.restoreAllMocks())

describe('authenticated API calls', () => {
  it('sends the configured token to every newly protected endpoint', async () => {
    vi.stubGlobal(
      'fetch',
      vi.fn(async () => new Response(JSON.stringify({}), { status: 200 })),
    )

    await createSession()
    await getIntelStatus()
    await getTools()

    const calls = vi.mocked(fetch).mock.calls
    expect(calls).toHaveLength(3)
    for (const [, init] of calls) {
      expect(new Headers(init?.headers).get('Authorization')).toBe('Bearer dev')
    }
  })
})

describe('turn lifecycle API', () => {
  it('posts structural lifecycle actions', async () => {
    const response = { status: 'started', draft: { draft_id: 'd1', session_id: 's1', revision: 1, lifecycle: 'active', prompt: '', plan: { steps: [] }, validation: { valid: true, errors: [], guidance: [] } } }
    vi.stubGlobal('fetch', vi.fn(async () => new Response(JSON.stringify(response), { status: 200 })))

    await startTurnDraft('s1', 'Hello')
    await updateTurnDraft('s1', 'd1', 1, 'Edited')
    await previewTurnDraft('s1', 'd1', 2)
    await commitTurnDraft('s1', 'd1', 2)
    const calls = vi.mocked(fetch).mock.calls
    const firstBody = JSON.parse(String(calls[0][1]?.body))
    expect(firstBody).toEqual({ action: 'start_turn', prompt: 'Hello' })
    expect(calls[0][1]?.body).toContain('start_turn')
    expect(calls[1][1]?.body).toContain('update_draft')
    expect(calls[2][1]?.body).toContain('preview_draft')
    expect(calls[3][1]?.body).toContain('commit_turn')
  })

  it('round-trips the complete normalized plan through lifecycle requests', async () => {
    const plan: TurnDraftPlan = {
      actor_id: 'hero-7',
      ruleset: '5.5e',
      steps: [{
        kind: 'cast',
        ruleset: '5.5e',
        spell_id: 'ray-of-frost',
        tool: 'attack',
        args: 'versatile',
        target_id: 'goblin-1',
        target_ids: ['goblin-1', 'goblin-2'],
      }],
    }
    const response = {
      status: 'started',
      draft: {
        draft_id: 'd1',
        session_id: 's1',
        revision: 4,
        lifecycle: 'active',
        prompt: 'Freeze them',
        plan,
        validation: { valid: true, errors: [], guidance: [] },
      },
    }
    vi.stubGlobal('fetch', vi.fn(async () => new Response(JSON.stringify(response), { status: 200 })))

    await startTurnDraft('s1', 'Freeze them', plan)
    await updateTurnDraft('s1', 'd1', 4, 'Freeze them now', plan)
    await previewTurnDraft('s1', 'd1', 5)
    await commitTurnDraft('s1', 'd1', 5)
    await cancelTurnDraft('s1', 'd1', 5)
    await restartTurnDraft('s1', 'd1', 5)

    const bodies = vi.mocked(fetch).mock.calls.map((call) => JSON.parse(String(call[1]?.body)))
    expect(bodies[0].plan).toEqual(plan)
    expect(bodies[1]).toMatchObject({ prompt: 'Freeze them now', plan })
    expect(bodies[5]).toMatchObject({ draft_id: 'd1', revision: 5 })
  })
})
