// @vitest-environment node
import { describe, expect, it } from 'vitest'

import config from './vite.config'

const expectedProxy = {
  target: 'http://127.0.0.1:5000',
  changeOrigin: true,
  ws: true,
}

describe('Vite proxy configuration', () => {
  it.each([
    ['development server', config.server],
    ['preview server', config.preview],
  ])('proxies /api through the %s with WebSocket upgrades', (_name, server) => {
    expect(server?.proxy?.['/api']).toMatchObject(expectedProxy)
  })
})
