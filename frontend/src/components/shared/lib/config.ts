const DEFAULT_API_URL = ''
const DEFAULT_TOKEN = 'dev'

export function getApiBaseUrl(): string {
  const configured = import.meta.env.VITE_API_BASE_URL as string | undefined
  return configured?.trim() || DEFAULT_API_URL
}

export function getApiToken(): string {
  const configured = import.meta.env.VITE_API_TOKEN as string | undefined
  return configured && configured.trim() ? configured : DEFAULT_TOKEN
}

export function toWebSocketUrl(sessionId: string): string {
  const base = new URL(getApiBaseUrl() || globalThis.location.origin)
  base.protocol =
    base.protocol === 'https:' || base.protocol === 'wss:' ? 'wss:' : 'ws:'
  base.pathname = `/api/v1/ws/sessions/${encodeURIComponent(sessionId)}`
  base.search = ''
  base.searchParams.set('token', getApiToken())
  return base.toString()
}
