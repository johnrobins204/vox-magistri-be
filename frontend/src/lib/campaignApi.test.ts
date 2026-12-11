import { afterEach, describe, expect, it, vi } from 'vitest'

import { createSession, generateCampaignPrompt, openSession } from './api'
import { PLACEHOLDER_CHARACTER } from './character'
import type {
  CampaignPromptSuggestionReq,
  CampaignSetup,
} from '../types'

afterEach(() => {
  vi.unstubAllGlobals()
})

describe('campaign API helpers', () => {
  it('posts character and campaign setup together and keeps legacy create valid', async () => {
    const fetchMock = vi
      .fn()
      .mockResolvedValueOnce(
        new Response(JSON.stringify({ session_id: 'session-1', capabilities: {} }), {
          status: 200,
          headers: { 'Content-Type': 'application/json' },
        }),
      )
      .mockResolvedValueOnce(
        new Response(JSON.stringify({ session_id: 'session-2', capabilities: {} }), {
          status: 200,
          headers: { 'Content-Type': 'application/json' },
        }),
      )
    vi.stubGlobal('fetch', fetchMock)
    const setup: CampaignSetup = {
      prompt: 'Explore a drowned library',
      selected_entity_ids: ['entity-1', 'entity-2'],
    }

    await createSession(PLACEHOLDER_CHARACTER, setup)
    expect(fetchMock).toHaveBeenCalledTimes(1)
    const [, init] = fetchMock.mock.calls[0] as [string, RequestInit]
    expect(init.method).toBe('POST')
    expect(JSON.parse(String(init.body))).toMatchObject({
      character: { id: 'placeholder-hero', name: 'Kaelen' },
      campaign_setup: setup,
    })

    fetchMock.mockClear()
    await createSession()
    expect(fetchMock).toHaveBeenCalledWith(
      'http://127.0.0.1:5000/api/v1/sessions',
      {
        method: 'POST',
        headers: {
          Authorization: 'Bearer dev',
          'Content-Type': 'application/json',
        },
      },
    )
  })

  it('calls the exact authenticated suggestion and opening routes', async () => {
    const fetchMock = vi
      .fn()
      .mockResolvedValueOnce(
        new Response(JSON.stringify({ prompt: 'A storm closes the harbor' }), {
          status: 200,
          headers: { 'Content-Type': 'application/json' },
        }),
      )
      .mockResolvedValueOnce(
        new Response(
          JSON.stringify({
            id: 'message-1',
            role: 'assistant',
            content: 'The harbor bell tolls.',
            status: 'completed',
            meta: { kind: 'narrative' },
          }),
          { status: 200, headers: { 'Content-Type': 'application/json' } },
        ),
      )
    vi.stubGlobal('fetch', fetchMock)
    const suggestion: CampaignPromptSuggestionReq = {
      brief: 'storm and secrets',
      character: null,
      selected_entity_ids: ['entity-1'],
    }

    await expect(generateCampaignPrompt(suggestion)).resolves.toEqual({
      prompt: 'A storm closes the harbor',
    })
    await expect(openSession('session 1')).resolves.toMatchObject({
      id: 'message-1',
      role: 'assistant',
      content: 'The harbor bell tolls.',
      status: 'completed',
      meta: { kind: 'narrative' },
    })

    expect(fetchMock.mock.calls[0]).toEqual([
      'http://127.0.0.1:5000/api/v1/campaigns/prompt-suggestion',
      expect.objectContaining({
        method: 'POST',
        headers: expect.objectContaining({ Authorization: 'Bearer dev' }),
        body: JSON.stringify(suggestion),
      }),
    ])
    expect(fetchMock.mock.calls[1]).toEqual([
      'http://127.0.0.1:5000/api/v1/sessions/session%201/opening',
      expect.objectContaining({
        method: 'POST',
        headers: expect.objectContaining({ Authorization: 'Bearer dev' }),
      }),
    ])
  })

  it('surfaces FastAPI details and keeps fallback for malformed or non-JSON errors', async () => {
    vi.stubGlobal(
      'fetch',
      vi
        .fn()
        .mockResolvedValueOnce(
          new Response(JSON.stringify({ detail: 'Suggestion unavailable' }), { status: 503 }),
        )
        .mockResolvedValueOnce(new Response('not json', { status: 502 }))
        .mockResolvedValueOnce(new Response(JSON.stringify({ detail: 'Opening missing' }), { status: 404 })),
    )

    await expect(
      generateCampaignPrompt({
        brief: null,
        character: null,
        selected_entity_ids: [],
      }),
    ).rejects.toThrow('Suggestion unavailable')
    await expect(
      openSession('session-1'),
    ).rejects.toThrow('Request failed: 502')
    await expect(
      openSession('session-2'),
    ).rejects.toThrow('Opening missing')
  })
})
