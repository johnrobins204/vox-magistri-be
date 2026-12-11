import { afterEach, describe, expect, it, vi } from 'vitest'

import { toWebSocketUrl } from './config'
import { openSessionSocket } from './ws'

afterEach(() => {
  vi.unstubAllEnvs()
  vi.unstubAllGlobals()
})

describe('toWebSocketUrl', () => {
  it.each([
    ['http://example.test:5000', 'ws:'],
    ['https://example.test', 'wss:'],
    ['ws://example.test:5000', 'ws:'],
    ['wss://example.test', 'wss:'],
  ])('uses the WebSocket protocol for %s', (baseUrl, protocol) => {
    vi.stubEnv('VITE_API_BASE_URL', `${baseUrl}/ignored?token=stale`)
    vi.stubEnv('VITE_API_TOKEN', 'local token&value')

    const result = new URL(toWebSocketUrl('session 1'))

    expect(result.protocol).toBe(protocol)
    expect(result.host).toBe(new URL(baseUrl).host)
    expect(result.pathname).toBe('/api/v1/ws/sessions/session%201')
    expect(result.searchParams.getAll('token')).toEqual(['local token&value'])
    expect(result.search.slice(1).split('&')).toEqual(['token=local+token%26value'])
    expect(result.search).toContain('token=local+token%26value')
  })
})

describe('openSessionSocket', () => {
  it('uses the authenticated URL without changing socket actions or event delivery', () => {
    vi.stubEnv('VITE_API_BASE_URL', 'https://example.test')
    vi.stubEnv('VITE_API_TOKEN', 'token/with spaces')
    const listeners = new Map<string, EventListener>()
    const socket = {
      addEventListener: vi.fn((type: string, listener: EventListener) => {
        listeners.set(type, listener)
      }),
      send: vi.fn(),
      close: vi.fn(),
    }
    const WebSocketMock = vi.fn(function (_url: string) {
      return socket
    })
    vi.stubGlobal('WebSocket', WebSocketMock)
    const onEvent = vi.fn()
    const onOpen = vi.fn()

    const session = openSessionSocket('session-1', {
      onEvent,
      onOpen,
      onClose: vi.fn(),
      onError: vi.fn(),
    })
    session.sendUserMessage('Hello', 'client-1', false)
    listeners.get('open')?.(new Event('open'))
    listeners.get('message')?.(
      new MessageEvent('message', { data: '{"type":"status"}' }),
    )

    const [socketUrl] = WebSocketMock.mock.calls[0]
    const url = new URL(socketUrl)
    expect(url.pathname).toBe('/api/v1/ws/sessions/session-1')
    expect(url.searchParams.getAll('token')).toEqual(['token/with spaces'])
    expect(socket.send).toHaveBeenCalledWith(
      JSON.stringify({
        action: 'user_message',
        text: 'Hello',
        client_message_id: 'client-1',
        narrative_only: false,
      }),
    )
    expect(onOpen).toHaveBeenCalledOnce()
    expect(onEvent).toHaveBeenCalledWith({ type: 'status' })
  })
})
