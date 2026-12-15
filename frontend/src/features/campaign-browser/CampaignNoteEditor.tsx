import React, { useEffect, useState } from 'react'
import type { CampaignNote } from '../../types'
import {
  createCampaignNote,
  deleteCampaignNote,
  updateCampaignNote,
} from '../../shared/lib/api'

export interface CampaignNoteEditorProps {
  sessionId: string
  note: CampaignNote | null
  onSaved: (note: CampaignNote) => void
  onDeleted: (noteId: string) => void
  onCancel: () => void
}

export const CampaignNoteEditor: React.FC<CampaignNoteEditorProps> = ({
  sessionId,
  note,
  onSaved,
  onDeleted,
  onCancel,
}) => {
  const [title, setTitle] = useState(note?.title ?? '')
  const [content, setContent] = useState(note?.content ?? '')
  const [error, setError] = useState('')
  const [saving, setSaving] = useState(false)

  useEffect(() => {
    setTitle(note?.title ?? '')
    setContent(note?.content ?? '')
    setError('')
  }, [note])

  const save = async () => {
    setSaving(true)
    setError('')
    try {
      const saved = note
        ? await updateCampaignNote(note.id, { title, content })
        : await createCampaignNote(sessionId, { title, content })
      onSaved(saved)
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : 'Failed to save note')
    } finally {
      setSaving(false)
    }
  }

  const remove = async () => {
    if (!note) return
    setSaving(true)
    setError('')
    try {
      await deleteCampaignNote(note.id)
      onDeleted(note.id)
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : 'Failed to delete note')
    } finally {
      setSaving(false)
    }
  }

  return (
    <div className="campaign-note-editor campaign-workspace compact-controls" aria-label="Campaign note editor" aria-live="polite">
      <label>
        Title
        <input
          aria-label="Note title"
          value={title}
          maxLength={120}
          onChange={(event) => setTitle(event.target.value)}
        />
      </label>
      <label>
        Content
        <textarea
          aria-label="Note content"
          value={content}
          maxLength={16384}
          onChange={(event) => setContent(event.target.value)}
        />
      </label>
      {error ? <p role="alert">{error}</p> : null}
      {saving ? <p className="campaign-note-status status-text" role="status">Saving…</p> : null}
      <button type="button" className="button" disabled={saving || title.trim().length === 0} onClick={save}>
        Save
      </button>
      {note ? (
        <button type="button" className="button" disabled={saving} onClick={remove}>Delete</button>
      ) : null}
      <button type="button" className="button" disabled={saving} onClick={onCancel}>Close</button>
    </div>
  )
}
