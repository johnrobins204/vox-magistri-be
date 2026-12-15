import { describe, expect, it } from 'vitest'
import { projectTranscript } from './kind'
import type { Message } from '../../types'

function message(id: string, kind?: 'narrative' | 'admin'): Message {
  return {
    id,
    client_message_id: null,
    role: 'assistant',
    content: id,
    status: 'completed',
    canon: true,
    meta: kind ? { kind } : null,
    created_at: `2026-01-01T00:00:0${id.length}Z`,
    updated_at: `2026-01-01T00:00:0${id.length}Z`,
  }
}

describe('kind transcript projections', () => {
  it('Story contains narrative rows and legacy missing-kind rows', () => {
    const rows = [message('legacy'), message('canon', 'narrative'), message('admin', 'admin')]
    expect(projectTranscript(rows, 'story').map((row) => row.id)).toEqual(['legacy', 'canon'])
  })

  it('Admin contains only server-owned admin rows', () => {
    const rows = [message('legacy'), message('canon', 'narrative'), message('admin', 'admin')]
    expect(projectTranscript(rows, 'admin').map((row) => row.id)).toEqual(['admin'])
  })
})
