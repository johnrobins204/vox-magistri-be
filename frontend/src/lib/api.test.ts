// @vitest-environment jsdom
import { afterEach, describe, expect, it, vi } from 'vitest'
import {
  cancelTurnDraft,
  commitTurnDraft,
  createSession,
  generateCampaignPrompt,
  getAboutMetadata,
  getIntelStatus,
  getTools,
  listCharacters,
  previewTurnDraft,
  restartTurnDraft,
  startTurnDraft,
  updateTurnDraft,
  type TurnDraftPlan,
} from './api'
import { newCharacter } from './character'

afterEach(() => {
  vi.restoreAllMocks()
  vi.unstubAllEnvs()
  vi.unstubAllGlobals()
})

describe('API base URL', () => {
  it.each([undefined, '', '   '])(
    'calls representative HTTP helpers at /api when the configured base is %s',
    async (configured) => {
      vi.stubEnv('VITE_API_BASE_URL', configured)
      vi.stubGlobal(
        'fetch',
        vi.fn(async () => new Response(JSON.stringify({}), { status: 200 })),
      )

      await getAboutMetadata()

      expect(fetch).toHaveBeenCalledWith('/api/v1/about')
    },
  )

  it.each([
    'http://api.example.test:5000',
    'https://api.example.test',
    'ws://api.example.test:5000',
    'wss://api.example.test',
  ])('preserves the explicit %s base for HTTP calls', async (configured) => {
    vi.stubEnv('VITE_API_BASE_URL', configured)
    vi.stubGlobal(
      'fetch',
      vi.fn(async () => new Response(JSON.stringify({}), { status: 200 })),
    )

    await getAboutMetadata()

    expect(fetch).toHaveBeenCalledWith(`${configured}/api/v1/about`)
  })
})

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

describe('character roster API', () => {
  it('posts canonical character objects unchanged to session and campaign prompt APIs', async () => {
    const fetchMock = vi.fn(async (url: string, _init?: RequestInit) =>
      new Response(
        JSON.stringify(
          url.endsWith('/campaigns/prompt-suggestion')
            ? { prompt: 'Begin here' }
            : { session_id: 'session-1', capabilities: {} },
        ),
        { status: 200 },
      ),
    )
    vi.stubGlobal('fetch', fetchMock)
    const character = {
      ...newCharacter(),
      identity: {
        ...newCharacter().identity,
        name: 'Canonical Hero',
        species_slug: 'elf',
      },
    }

    await createSession(character)
    await generateCampaignPrompt({
      brief: 'Begin',
      character,
      selected_entity_ids: [],
    })

    const calls = fetchMock.mock.calls as [string, RequestInit][]
    expect(JSON.parse(String(calls[0][1]?.body))).toEqual({ character })
    expect(JSON.parse(String(calls[1][1]?.body))).toEqual({
      brief: 'Begin',
      character,
      selected_entity_ids: [],
    })
  })

  it('returns the complete character-list envelope unchanged from one authenticated GET', async () => {
    vi.stubEnv('VITE_API_BASE_URL', 'https://example.test')
    vi.stubEnv('VITE_API_TOKEN', 'roster-token')
    const envelope = {
      characters: [{
        id: 'hero-1',
        identity: { name: 'Mira', personality_traits: ['curious'], updated_at: '2026-01-01T00:00:00Z' },
        proficiencies: { skills: ['arcana'], languages: ['Common'], updated_at: '2026-01-01T00:00:00Z' },
        hit_points: { current: 7, maximum: 9, temporary: 2 },
        ac: 14,
        abilities: { strength: 8, dexterity: 16, constitution: 12, intelligence: 18, wisdom: 13, charisma: 10 },
        conditions: ['invisible'],
        treasure: { purse: { cp: 1, sp: 2, ep: 3, gp: 4, pp: 5 }, valuables: [] },
        notes: 'Keeps a red journal.',
        inventory: { equipment: { weapons: [], armor: [], wondrous_items: [] }, containers: [] },
        mounts_and_vehicles: [{ id: 'mount-1', name: 'Comet' }],
        strongholds: [{ id: 'keep-1', name: 'North Tower' }],
        ruleset: '5.5e',
        economy_profile: { combat_stats: { speed_walk: 30 }, resources: { features: {}, inventory_charges: {} } },
        spellcasting: { spellcasting_ability: 'intelligence', slots: { 1: { remaining: 2 } }, spells: [] },
        progression: { classes: [{ class_slug: 'wizard', level: 3 }], xp: 900 },
        skills: { misc_skill_bonuses: { arcana: 1 }, passive_bonuses: { perception: 2 } },
        updated_at: '2026-01-02T03:04:05Z',
      }],
    }
    vi.stubGlobal('fetch', vi.fn(async () => new Response(JSON.stringify(envelope), { status: 200 })))

    await expect(listCharacters()).resolves.toEqual(envelope)

    expect(fetch).toHaveBeenCalledTimes(1)
    const [url, init] = vi.mocked(fetch).mock.calls[0]
    expect(url).toBe('https://example.test/api/v1/characters')
    expect(init?.method).toBe('GET')
    expect(init?.body).toBeUndefined()
    expect(new Headers(init?.headers).get('Authorization')).toBe('Bearer roster-token')
  })

  it('distinguishes an empty roster from HTTP and network failures', async () => {
    const fetchMock = vi.fn()
      .mockResolvedValueOnce(new Response(JSON.stringify({ characters: [] }), { status: 200 }))
      .mockResolvedValueOnce(new Response(JSON.stringify({ detail: 'Roster unavailable' }), { status: 503 }))
      .mockRejectedValueOnce(new Error('network down'))
    vi.stubGlobal('fetch', fetchMock)

    await expect(listCharacters()).resolves.toEqual({ characters: [] })
    await expect(listCharacters()).rejects.toThrow('Roster unavailable')
    await expect(listCharacters()).rejects.toThrow('network down')
    expect(fetchMock).toHaveBeenCalledTimes(3)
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
