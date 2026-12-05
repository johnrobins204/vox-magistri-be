import { beforeEach, describe, expect, it, vi } from 'vitest'

vi.mock('./api', () => ({
  createWorldEntity: vi.fn(),
}))

import { createWorldEntity } from './api'
import {
  prepareManualWorldPin,
  submitManualWorldPin,
} from './manualWorldPin'

describe('manual world pin request preparation', () => {
  beforeEach(() => {
    vi.mocked(createWorldEntity).mockReset()
  })

  it('prepares a trimmed pending draft with narration-derived notes', () => {
    const result = prepareManualWorldPin(
      '  Copper Dragon  ',
      'Before. The Copper Dragon watches. After.',
      'session-1',
    )
    expect(result.kind).toBe('draft')
    if (result.kind === 'draft') {
      expect(result.draft).toEqual({
        name: 'Copper Dragon',
        kind: 'other',
        aliases: [],
        notes: 'Before. The Copper Dragon watches. After.',
        status: 'pending',
        session_id: 'session-1',
      })
    }
  })

  it('rejects empty selections and truncates names above 120 characters', () => {
    expect(prepareManualWorldPin('   ', 'Narration', 'session-1').kind).toBe('empty')
    const boundary = prepareManualWorldPin('x'.repeat(120), 'Narration', 'session-1')
    const oversized = prepareManualWorldPin('x'.repeat(121), 'Narration ' + 'x'.repeat(121), 'session-1')
    expect(boundary.kind).toBe('draft')
    expect(oversized.kind).toBe('draft')
    if (oversized.kind === 'draft') {
      expect(oversized.draft.name).toHaveLength(120)
      expect(oversized.draft.notes).toContain('x'.repeat(121))
    }
  })

  it('keeps a bounded contiguous notes window without evidence', () => {
    const before = 'Before sentence. '
    const selected = 'The hidden archive'
    const after = ' After sentence.'
    const result = prepareManualWorldPin(
      selected,
      before + selected + after + ' tail '.repeat(300),
      'session-1',
    )
    expect(result.kind).toBe('draft')
    if (result.kind === 'draft') {
      expect(result.draft.notes!.length).toBeLessThanOrEqual(1000)
      expect(result.draft.notes).toContain(selected)
      expect(result.draft).not.toHaveProperty('evidence')
    }
  })

  it('uses only the sentence window around the selection', () => {
    const result = prepareManualWorldPin(
      'Chosen name',
      'Unrelated earlier sentence. Before sentence. Chosen name appears here. After sentence. Unrelated later sentence.',
      'session-1',
    )
    expect(result.kind).toBe('draft')
    if (result.kind === 'draft') {
      expect(result.draft.notes).toBe(
        'Before sentence. Chosen name appears here. After sentence.',
      )
    }
  })

  it('submits exactly once and propagates the returned entity', async () => {
    const result = prepareManualWorldPin('Mira', 'Mira enters.', 'session-1')
    expect(result.kind).toBe('draft')
    if (result.kind !== 'draft') return
    const returned = { id: 'entity-1', name: 'Mira', status: 'pending' }
    vi.mocked(createWorldEntity).mockResolvedValue(returned as never)

    await expect(submitManualWorldPin(result.draft)).resolves.toBe(returned)
    expect(createWorldEntity).toHaveBeenCalledTimes(1)
    expect(createWorldEntity).toHaveBeenCalledWith(result.draft)
  })
})
