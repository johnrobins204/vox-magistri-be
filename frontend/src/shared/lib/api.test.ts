
import {
  getTurnInterviewHistory,
  submitTurnInterview,
} from "./api";
// @vitest-environment jsdom
import { afterEach, describe, expect, it, vi } from 'vitest'
import {
  cancelTurnDraft,
  commitTurnDraft,
  createSession,
  generateCampaignPrompt,
  getAboutMetadata,
  getArmor,
  getBackgrounds,
  getClasses,
  getConditions,
  getCreatureNarrative,
  getCreatures,
  getFeats,
  getIntelStatus,
  getMagicItems,
  getRules,
  getSections,
  getSpecies,
  getSpells,
  getTools,
  getWeapons,
  listCharacters,
  listMessages,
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

describe('paged reference APIs', () => {
  const loaders = [
    ['species', getSpecies],
    ['classes', getClasses],
    ['weapons', getWeapons],
    ['rules', getRules],
    ['creatures', getCreatures],
    ['backgrounds', getBackgrounds],
    ['armor', getArmor],
    ['conditions', getConditions],
    ['feats', getFeats],
    ['magicitems', getMagicItems],
    ['sections', getSections],
    ['spells', getSpells],
  ] as const

  it.each(loaders)('collects ordered %s pages and preserves the array contract', async (dataset, load) => {
    const makeEntry = (index: number) => ({
      id: `${dataset}-${index}`,
      name: `Entry ${index}`,
      ...(dataset === 'classes' ? {
        source_key: `${dataset}-${index}`,
        document_key: 'synthetic',
        features: [],
        subclass_of: null,
      } : {}),
    })

    const firstPage = Array.from({ length: 200 }, (_, index) => makeEntry(index))
    const first = firstPage[0]
    const second = { id: `${dataset}-2`, name: 'Second' }
    if (dataset === 'classes') {
      Object.assign(second, {
        source_key: `${dataset}-second`,
        document_key: 'synthetic',
        features: [],
        subclass_of: null,
      })
    }
    const fetchMock = vi.fn()
      .mockResolvedValueOnce(new Response(JSON.stringify({
        dataset,
        page: 1,
        page_size: 200,
        total: 201,
        next_page: 2,
        entries: firstPage,
      }), { status: 200 }))
      .mockResolvedValueOnce(new Response(JSON.stringify({
        dataset,
        page: 2,
        page_size: 200,
        total: 201,
        next_page: null,
        entries: [second],
      }), { status: 200 }))
    vi.stubGlobal('fetch', fetchMock)

    await expect(load()).resolves.toEqual([first, ...firstPage.slice(1), second])
    expect(fetchMock.mock.calls.map(([url]) => url)).toEqual([
      `/api/v1/reference/${dataset}?page=1&page_size=200`,
      `/api/v1/reference/${dataset}?page=2&page_size=200`,
    ])
  })

  it.each([
    ['missing dataset', { page: 1, page_size: 200, total: 0, next_page: null, entries: [] }],
    ['wrong dataset', { dataset: 'classes', page: 1, page_size: 200, total: 0, next_page: null, entries: [] }],
    ['missing page', { dataset: 'species', page_size: 200, total: 0, next_page: null, entries: [] }],
    ['invalid page', { dataset: 'species', page: 0, page_size: 200, total: 0, next_page: null, entries: [] }],
    ['missing page size', { dataset: 'species', page: 1, total: 0, next_page: null, entries: [] }],
    ['mismatched page size', { dataset: 'species', page: 1, page_size: 50, total: 0, next_page: null, entries: [] }],
    ['missing total', { dataset: 'species', page: 1, page_size: 200, next_page: null, entries: [] }],
    ['invalid total', { dataset: 'species', page: 1, page_size: 200, total: -1, next_page: null, entries: [] }],
    ['missing next page', { dataset: 'species', page: 1, page_size: 200, total: 0, entries: [] }],
    ['invalid next page', { dataset: 'species', page: 1, page_size: 200, total: 1, next_page: 3, entries: [{ id: 'one' }] }],
    ['missing entries', { dataset: 'species', page: 1, page_size: 200, total: 0, next_page: null }],
    ['non-array entries', { dataset: 'species', page: 1, page_size: 200, total: 0, next_page: null, entries: {} }],
    ['terminal total mismatch', { dataset: 'species', page: 1, page_size: 200, total: 2, next_page: null, entries: [{ id: 'one' }] }],
  ])('rejects a malformed page envelope: %s', async (_case, payload) => {
    vi.stubGlobal(
      'fetch',
      vi.fn()
        .mockResolvedValueOnce(new Response(JSON.stringify(payload), { status: 200 }))
        .mockRejectedValue(new Error('unexpected pagination request')),
    )

    await expect(getSpecies()).rejects.toThrow('Invalid species catalog response')
  })

  it('rejects repeated next pages instead of returning partial data', async () => {
    const firstEntry = { id: 'first' }
    const secondEntry = { id: 'second' }
    vi.stubGlobal('fetch', vi.fn()
      .mockResolvedValueOnce(new Response(JSON.stringify({
        dataset: 'species',
        page: 1,
        page_size: 200,
        total: 202,
        next_page: 2,
        entries: Array.from({ length: 200 }, (_, index) => ({ id: `entry-${index}` })),
      }), { status: 200 }))
      .mockResolvedValueOnce(new Response(JSON.stringify({
        dataset: 'species',
        page: 2,
        page_size: 200,
        total: 202,
        next_page: 2,
        entries: [firstEntry, secondEntry],
      }), { status: 200 }))
      .mockRejectedValue(new Error('unexpected pagination request')))

    await expect(getSpecies()).rejects.toThrow('Invalid species catalog response')
    expect(fetch).toHaveBeenCalledTimes(2)
  })

  it('rejects page and total metadata changes between pages', async () => {
    vi.stubGlobal('fetch', vi.fn()
      .mockResolvedValueOnce(new Response(JSON.stringify({
        dataset: 'species',
        page: 1,
        page_size: 200,
        total: 201,
        next_page: 2,
        entries: Array.from({ length: 200 }, (_, index) => ({ id: `entry-${index}` })),
      }), { status: 200 }))
      .mockResolvedValueOnce(new Response(JSON.stringify({
        dataset: 'species',
        page: 3,
        page_size: 200,
        total: 202,
        next_page: null,
        entries: [{ id: 'last' }],
      }), { status: 200 }))
      .mockRejectedValue(new Error('unexpected pagination request')))

    await expect(getSpecies()).rejects.toThrow('Invalid species catalog response')
  })

  it.each([
    ['armor', getArmor],
    ['conditions', getConditions],
    ['feats', getFeats],
    ['magicitems', getMagicItems],
    ['sections', getSections],
    ['spells', getSpells],
  ] as const)('rejects failed and malformed later pages for %s', async (dataset, load) => {
    const firstPage = Array.from({ length: 200 }, (_, index) => ({
      id: `${dataset}-${index}`,
      name: `Entry ${index}`,
    }))
    vi.stubGlobal('fetch', vi.fn()
      .mockResolvedValueOnce(new Response(JSON.stringify({
        dataset,
        page: 1,
        page_size: 200,
        total: 201,
        next_page: 2,
        entries: firstPage,
      }), { status: 200 }))
      .mockResolvedValueOnce(new Response(JSON.stringify({
        detail: `${dataset} unavailable`,
      }), { status: 503 })))

    await expect(load()).rejects.toThrow(`${dataset} unavailable`)
    expect(fetch).toHaveBeenCalledTimes(2)
  })

  it.each([
    ['armor', getArmor],
    ['conditions', getConditions],
    ['feats', getFeats],
    ['magicitems', getMagicItems],
    ['sections', getSections],
    ['spells', getSpells],
  ] as const)('rejects malformed later-page metadata without partial %s entries', async (dataset, load) => {
    vi.stubGlobal('fetch', vi.fn()
      .mockResolvedValueOnce(new Response(JSON.stringify({
        dataset,
        page: 1,
        page_size: 200,
        total: 201,
        next_page: 2,
        entries: Array.from({ length: 200 }, (_, index) => ({
          id: `${dataset}-${index}`,
          name: `Entry ${index}`,
        })),
      }), { status: 200 }))
      .mockResolvedValueOnce(new Response(JSON.stringify({
        dataset,
        page: 3,
        page_size: 200,
        total: 201,
        next_page: null,
        entries: [{ id: `${dataset}-last`, name: "Last entry" }],
      }), { status: 200 })))

    await expect(load()).rejects.toThrow(`Invalid ${dataset} catalog response`)
    expect(fetch).toHaveBeenCalledTimes(2)
  })
})

describe('creature narrative API', () => {
  const clean = {
    state: 'clean',
    debug_enabled: false,
    id: 'marsh/lurker',
    name: 'Marsh Lurker',
    source_key: 'marsh-lurker',
    source: 'Test Bestiary',
    publisher: 'Test Publisher',
    document_key: 'test',
    document_version: '1',
    source_file: 'test_marsh-lurker_compendium_v1.json',
    model: 'test-model',
    template: 'compendium_v1',
    narrative: 'A watchful creature moves through the reeds.',
    audit: {
      forbidden_hits: [],
      mechanics_leaks: [],
      second_person_hits: [],
    },
    messages: [
      { role: 'system', content: 'Stored prompt, not executable.' },
      { role: 'user', content: 'Describe Marsh Lurker.' },
    ],
  }

  it('gets the encoded dedicated read contract for a creature', async () => {
    vi.stubGlobal('fetch', vi.fn(async () => new Response(JSON.stringify(clean), { status: 200 })))

    await expect(getCreatureNarrative('marsh/lurker')).resolves.toEqual(clean)

    expect(fetch).toHaveBeenCalledWith(
      '/api/v1/reference/creatures/marsh%2Flurker/narrative',
    )
  })

  it.each([
    ['clean', clean],
    ['needs_review', {
      ...clean,
      state: 'needs_review',
      reason: 'Audit hits require review.',
      evidence: clean.audit,
      audit: undefined,
      messages: undefined,
      narrative: undefined,
    }],
    ['unavailable', {
      ...clean,
      state: 'unavailable',
      reason: 'No narrative mapping.',
      evidence: { candidate_ids: [] },
      model: undefined,
      template: undefined,
      source_file: undefined,
      audit: undefined,
      messages: undefined,
      narrative: undefined,
    }],
  ])('accepts the %s discriminant', async (_state, payload) => {
    vi.stubGlobal('fetch', vi.fn(async () => new Response(JSON.stringify(payload), { status: 200 })))

    await expect(getCreatureNarrative(payload.id)).resolves.toEqual(payload)
  })

  it.each([
    null,
    {},
    { ...clean, state: 'unknown' },
    { ...clean, state: 'clean', narrative: null },
    { ...clean, state: 'clean', messages: [{ role: 'user' }] },
    { ...clean, state: 'needs_review', audit: undefined, narrative: undefined, messages: undefined, evidence: null, reason: 'Review' },
  ])('rejects a malformed narrative payload', async (payload) => {
    vi.stubGlobal('fetch', vi.fn(async () => new Response(JSON.stringify(payload), { status: 200 })))

    const creatureId = typeof payload === 'object'
      && payload !== null
      && 'id' in payload
      && typeof payload.id === 'string'
      ? payload.id
      : 'creature'
    await expect(getCreatureNarrative(creatureId)).rejects.toThrow(
      'Invalid creature narrative response',
    )
  })

  it('rejects a valid payload for a different creature', async () => {
    vi.stubGlobal('fetch', vi.fn(async () => new Response(JSON.stringify(clean), { status: 200 })))

    await expect(getCreatureNarrative('different-creature')).rejects.toThrow(
      'Invalid creature narrative response',
    )
  })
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

describe('message list API', () => {
  it('returns the canonical envelope unchanged and does not normalize a bare array', async () => {
    const envelope = {
      messages: [{
        id: 'message-1',
        client_message_id: null,
        role: 'assistant',
        content: 'Welcome back.',
        status: 'completed',
        canon: true,
        meta: {},
        created_at: '2026-12-15T00:00:00.000Z',
        updated_at: '2026-12-15T00:00:00.000Z',
      }],
      next_cursor: null,
      total: 1,
    }
    const bareMessages = envelope.messages
    vi.stubGlobal(
      'fetch',
      vi.fn()
        .mockResolvedValueOnce(new Response(JSON.stringify(envelope), { status: 200 }))
        .mockResolvedValueOnce(new Response(JSON.stringify(bareMessages), { status: 200 })),
    )

    await expect(listMessages('session-1')).resolves.toEqual(envelope)
    await expect(listMessages('session-legacy')).resolves.toEqual(bareMessages)

    expect(fetch).toHaveBeenNthCalledWith(
      1,
      '/api/v1/sessions/session-1/messages',
      expect.any(Object),
    )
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

describe('class reference API', () => {
  const validClasses = () => [
    {
      id: 'fighter',
      name: 'Fighter',
      edition: '5.5e',
      source: 'Synthetic SRD',
      publisher: 'Synthetic Publisher',
      third_party: false,
      source_key: 'synthetic-fighter',
      document_key: 'synthetic',
      document_version: null,
      caster_type: 'NONE',
      description: '',
      hit_dice: 'D10',
      primary_abilities: [],
      saving_throws: [],
      subclass_of: null,
      features: [
        {
          key: 'synthetic-fighting-style',
          name: 'Synthetic Fighting Style',
          desc: 'Choose a fighting style.',
          feature_type: 'CLASS_LEVEL_FEATURE',
          gained_at: [{ level: 1, detail: null }],
        },
      ],
    },
    {
      id: 'champion',
      name: 'Champion',
      edition: '5.5e',
      source: 'Synthetic SRD',
      publisher: 'Synthetic Publisher',
      third_party: false,
      source_key: 'synthetic-champion',
      document_key: 'synthetic',
      document_version: null,
      caster_type: 'NONE',
      description: '',
      hit_dice: null,
      primary_abilities: [],
      saving_throws: [],
      subclass_of: { key: 'synthetic-fighter', name: 'Fighter' },
      features: [
        {
          key: 'synthetic-remarkable-athlete',
          name: 'Synthetic Remarkable Athlete',
          desc: 'Athletic bonus.',
          feature_type: 'CLASS_LEVEL_FEATURE',
          gained_at: [{ level: 3, detail: null }],
        },
      ],
    },
  ]

  it('gets and validates the typed class collection, including an empty collection', async () => {
    vi.stubEnv('VITE_API_BASE_URL', 'https://example.test')
    const fetchMock = vi.fn()
      .mockResolvedValueOnce(new Response(JSON.stringify({
        dataset: 'classes',
        page: 1,
        page_size: 200,
        total: 2,
        next_page: null,
        entries: validClasses(),
      }), { status: 200 }))
      .mockResolvedValueOnce(new Response(JSON.stringify({
        dataset: 'classes',
        page: 1,
        page_size: 200,
        total: 0,
        next_page: null,
        entries: [],
      }), { status: 200 }))
    vi.stubGlobal('fetch', fetchMock)

    await expect(getClasses()).resolves.toEqual(validClasses())
    await expect(getClasses()).resolves.toEqual([])

    expect(fetchMock).toHaveBeenCalledTimes(2)
    expect(fetchMock.mock.calls[0][0]).toBe(
      'https://example.test/api/v1/reference/classes?page=1&page_size=200',
    )
  })

  it('propagates HTTP failures instead of returning an empty catalog', async () => {
    vi.stubGlobal(
      'fetch',
      vi.fn(async () => new Response(JSON.stringify({ detail: 'Catalog unavailable' }), { status: 503 })),
    )

    await expect(getClasses()).rejects.toThrow('Catalog unavailable')
  })

  it.each([
    ['missing id', { ...validClasses()[0], id: '' }],
    ['missing name', { ...validClasses()[0], name: '' }],
    ['missing source_key', { ...validClasses()[0], source_key: '' }],
    ['missing document_key type', { ...validClasses()[0], document_key: null }],
    ['non-array features', { ...validClasses()[0], features: null }],
    ['invalid subclass_of shape', { ...validClasses()[1], subclass_of: { key: 'x' } }],
  ])('rejects a malformed class entry: %s', async (_case, entry) => {
    vi.stubGlobal(
      'fetch',
      vi.fn(async () => new Response(JSON.stringify({
        dataset: 'classes',
        page: 1,
        page_size: 200,
        total: 1,
        next_page: null,
        entries: [entry],
      }), { status: 200 })),
    )

    await expect(getClasses()).rejects.toThrow('Invalid class catalog response')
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

describe("turn interview API", () => {
  it("submits a question with stable request identity", async () => {
    const response = {
      draft_id: "d1",
      revision: 2,
      message_id: "m1",
      reply_id: "r1",
      reply: "You can move toward the doorway.",
      authoritative: false,
    };

    vi.stubGlobal(
      "fetch",
      vi.fn(async () =>
        new Response(JSON.stringify(response), { status: 200 }),
      ),
    );

    const result = await submitTurnInterview("s1", {
      draft_id: "d1",
      revision: 2,
      request_id: "request-123",
      message: "Can I move?",
    });

    expect(result).toEqual(response);

    const [url, options] = vi.mocked(fetch).mock.calls[0];

    expect(String(url)).toContain(
      "/api/v1/sessions/s1/turn-workflow/interview",
    );
    expect(options?.method).toBe("POST");

    expect(JSON.parse(String(options?.body))).toEqual({
      draft_id: "d1",
      revision: 2,
      request_id: "request-123",
      message: "Can I move?",
    });
  });

  it("restores history for a specific draft revision", async () => {
    const history = {
      draft_id: "d1",
      revision: 3,
      messages: [
        { role: "user", content: "Can I attack?" },
        { role: "assistant", content: "You can attempt an attack." },
      ],
    };

    vi.stubGlobal(
      "fetch",
      vi.fn(async () =>
        new Response(JSON.stringify(history), { status: 200 }),
      ),
    );

    const result = await getTurnInterviewHistory("s1", "d1", 3);

    expect(result).toEqual(history);

    const [url, options] = vi.mocked(fetch).mock.calls[0];

    expect(options?.method).toBe("GET");

    const parsed = new URL(String(url), "http://localhost");

    expect(parsed.searchParams.get("draft_id")).toBe("d1");
    expect(parsed.searchParams.get("revision")).toBe("3");
  });

  it("propagates interview conflicts", async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn(async () =>
        new Response(
          JSON.stringify({ detail: "stale_revision" }),
          { status: 409 },
        ),
      ),
    );

    await expect(
      submitTurnInterview("s1", {
        draft_id: "d1",
        revision: 1,
        request_id: "request-123",
        message: "Can I move?",
      }),
    ).rejects.toThrow("stale_revision");
  });
});
