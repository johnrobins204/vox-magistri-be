import { afterEach, describe, expect, it, vi } from 'vitest'

import { getApiBaseUrl, toWebSocketUrl } from './config'
import { openSessionSocket } from './ws'

afterEach(() => {
  vi.unstubAllEnvs()
  vi.unstubAllGlobals()
})

describe('toWebSocketUrl', () => {
  it.each([undefined, '', '   '])(
    'uses a same-origin relative API base when VITE_API_BASE_URL is %s',
    (configured) => {
      vi.stubEnv('VITE_API_BASE_URL', configured)

      expect(getApiBaseUrl()).toBe('')
    },
  )

  it.each([
    ['http://play.example.test', 'ws://play.example.test'],
    ['https://play.example.test:8443', 'wss://play.example.test:8443'],
  ])('uses the %s page origin for a default socket', (origin, expectedOrigin) => {
    vi.stubEnv('VITE_API_BASE_URL', '')
    vi.stubEnv('VITE_API_TOKEN', 'local token&value')
    vi.stubGlobal('location', { origin })

    const result = new URL(toWebSocketUrl('session /1?'))

    expect(result.origin).toBe(expectedOrigin)
    expect(result.pathname).toBe('/api/v1/ws/sessions/session%20%2F1%3F')
    expect(result.searchParams.getAll('token')).toEqual(['local token&value'])
    expect(result.search.slice(1).split('&')).toEqual(['token=local+token%26value'])
  })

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
  it.each([
    ['', 'http://play.example.test', 'ws://play.example.test/api/v1/ws/sessions/session-1?token=token%2Fwith+spaces'],
    ['https://api.example.test/ignored?token=stale', 'http://play.example.test', 'wss://api.example.test/api/v1/ws/sessions/session-1?token=token%2Fwith+spaces'],
  ])('uses the authenticated URL without changing socket actions or event delivery', (baseUrl, pageOrigin, expectedUrl) => {
    vi.stubEnv('VITE_API_BASE_URL', baseUrl)
    vi.stubEnv('VITE_API_TOKEN', 'token/with spaces')
    vi.stubGlobal('location', { origin: pageOrigin })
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
    const onClose = vi.fn()
    const onError = vi.fn()

    const session = openSessionSocket('session-1', {
      onEvent,
      onOpen,
      onClose,
      onError,
    })
    session.sendUserMessage('Hello', 'client-1', false)
    session.sendStatus()
    session.sendRegenerate('message-1')
    session.sendCancel('message-2')
    listeners.get('open')?.(new Event('open'))
    listeners.get('message')?.(
      new MessageEvent('message', { data: '{"type":"status"}' }),
    )
    listeners.get('close')?.(new Event('close'))
    listeners.get('error')?.(new Event('error'))

    const [socketUrl] = WebSocketMock.mock.calls[0]
    expect(socketUrl).toBe(expectedUrl)
    expect(socket.send.mock.calls.map(([body]) => JSON.parse(body))).toEqual([
      {
        action: 'user_message',
        text: 'Hello',
        client_message_id: 'client-1',
        narrative_only: false,
      },
      { action: 'status' },
      { action: 'regenerate', message_id: 'message-1' },
      { action: 'cancel', message_id: 'message-2' },
    ])
    expect(onOpen).toHaveBeenCalledOnce()
    expect(onEvent).toHaveBeenCalledWith({ type: 'status' })
    expect(onClose).toHaveBeenCalledOnce()
    expect(onError).toHaveBeenCalledWith('WebSocket error')
    session.close()
    expect(socket.close).toHaveBeenCalledOnce()
  })
})
