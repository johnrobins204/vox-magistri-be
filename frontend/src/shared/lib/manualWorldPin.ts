import {
  createWorldEntity,
  type WorldEntityCreatePayload,
} from './api'
import type { WorldEntity } from '../../types'

export interface ManualWorldPinDraft extends WorldEntityCreatePayload {
  name: string
  kind: 'other'
  aliases: []
  notes: string
  status: 'pending'
  session_id: string | null
}

export type ManualWorldPinResult =
  | { kind: 'empty' }
  | { kind: 'draft'; draft: ManualWorldPinDraft }

const NAME_LIMIT = 120
const NOTES_LIMIT = 1000

interface SentenceRange {
  start: number
  end: number
}

function sentenceRanges(text: string): SentenceRange[] {
  if (!text) return []

  const ranges: SentenceRange[] = []
  let start = 0
  for (let index = 0; index < text.length; index += 1) {
    if (text[index] === '.' || text[index] === '!' || text[index] === '?' || text[index] === '\n') {
      const end = index + 1
      if (end > start) ranges.push({ start, end })
      start = end
      while (text[start] === ' ') start += 1
    }
  }
  if (start < text.length) ranges.push({ start, end: text.length })
  return ranges
}

function boundedNotes(narration: string, selection: string): string {
  const ranges = sentenceRanges(narration)
  const selectionIndex = narration.indexOf(selection)
  let windowStart = 0
  let windowEnd = narration.length

  if (selectionIndex >= 0) {
    let containing = ranges.find(
      (range) => selectionIndex >= range.start && selectionIndex < range.end,
    )
    if (!containing && ranges.length) {
      containing = ranges.find((range) => selectionIndex >= range.start) ?? ranges[0]
    }
    if (containing) {
      const containingIndex = ranges.indexOf(containing)
      windowStart = containingIndex > 0 ? ranges[containingIndex - 1].start : containing.start
      windowEnd =
        containingIndex + 1 < ranges.length
          ? ranges[containingIndex + 1].end
          : containing.end
    }
  }

  const window = narration.slice(windowStart, windowEnd).trim()
  if (window.length <= NOTES_LIMIT) return window
  if (selection.length <= NOTES_LIMIT) {
    const selectionOffset = window.indexOf(selection)
    if (selectionOffset >= 0) {
      const available = NOTES_LIMIT - selection.length
      const prefixLength = Math.min(selectionOffset, Math.floor(available / 2))
      const start = selectionOffset - prefixLength
      return window.slice(start, start + NOTES_LIMIT)
    }
    return selection.slice(0, NOTES_LIMIT)
  }
  return selection.slice(0, NOTES_LIMIT)
}

export function prepareManualWorldPin(
  rawSelection: string,
  narration: string,
  sessionId: string | null,
): ManualWorldPinResult {
  const name = rawSelection.trim()
  if (!name) return { kind: 'empty' }

  return {
    kind: 'draft',
    draft: {
      name: name.slice(0, NAME_LIMIT),
      kind: 'other',
      aliases: [],
      notes: boundedNotes(narration, name),
      status: 'pending',
      session_id: sessionId,
    },
  }
}

export const buildManualWorldPinDraft = prepareManualWorldPin

export async function submitManualWorldPin(
  draft: ManualWorldPinDraft,
): Promise<WorldEntity> {
  return createWorldEntity(draft)
}
