import { useEffect, useRef, useState, type FormEvent } from 'react'
import type { Character } from '../../shared/lib/character'
import type { CampaignSetup, WorldEntity } from '../../types'
import '../../styles/modules/NewCampaignModal.module.css'

export interface NewCampaignModalProps {
  open: boolean
  character: Character | null
  entities: WorldEntity[]
  pendingSessionId: string | null
  onClose: () => void
  onGenerate: (brief: string, selectedIds: string[]) => Promise<string>
  onStart: (setup: CampaignSetup) => Promise<void>
}

const PROMPT_MAX = 8000
const SELECTION_MAX = 12

export function NewCampaignModal({
  open,
  character,
  entities,
  pendingSessionId,
  onClose,
  onGenerate,
  onStart,
}: NewCampaignModalProps) {
  const characterLevel = character?.progression.classes.reduce(
    (total, entry) => total + entry.level,
    0,
  ) ?? 0
  const primaryClass = character?.progression.classes[0]?.class_slug ?? ''
  const characterDescriptor = character
    ? [character.identity.species_slug, primaryClass].filter(Boolean).join(' ')
    : ''
  const characterSummary = character
    ? [
        `Level ${characterLevel}`,
        character.identity.species_slug,
        primaryClass,
      ].filter(Boolean).join(' ')
    : ''
  const initialBrief = character
    ? `A new adventure for ${character.identity.name}, level ${characterLevel}${characterDescriptor ? ` ${characterDescriptor}` : ''}.`
    : ''
  const [prompt, setPrompt] = useState(initialBrief)
  const [selectedIds, setSelectedIds] = useState<string[]>([])
  const [generating, setGenerating] = useState(false)
  const [starting, setStarting] = useState(false)
  const [status, setStatus] = useState('')
  const [error, setError] = useState('')
  const openRef = useRef(open)
  const generationRef = useRef(0)

  useEffect(() => {
    openRef.current = open
  }, [open])

  useEffect(() => {
    if (!open) return
    const handleKeyDown = (event: KeyboardEvent) => {
      if (event.key === 'Escape') closeModal()
    }
    document.addEventListener('keydown', handleKeyDown)
    return () => document.removeEventListener('keydown', handleKeyDown)
  }, [open, onClose])

  if (!open) return null

  const canonEntities = entities.filter((entity) => entity.status === 'canon')
  const locked = pendingSessionId !== null

  const closeModal = () => {
    openRef.current = false
    generationRef.current += 1
    setGenerating(false)
    setStatus('')
    onClose()
  }

  const toggleEntity = (id: string) => {
    if (locked) return
    setSelectedIds((current) => {
      if (current.includes(id)) return current.filter((selectedId) => selectedId !== id)
      if (current.length >= SELECTION_MAX) return current
      return [...current, id]
    })
  }

  const handleGenerate = async () => {
    if (generating || starting || locked) return
    const brief = prompt
    const requestIds = [...selectedIds]
    const request = ++generationRef.current
    setError('')
    setStatus('Generating prompt…')
    setGenerating(true)
    try {
      const suggestion = await onGenerate(brief, requestIds)
      if (request === generationRef.current && openRef.current) {
        setPrompt(suggestion)
        setStatus('Prompt generated.')
      }
    } catch (err) {
      if (request === generationRef.current && openRef.current) {
        setError(err instanceof Error ? err.message : 'Failed to generate prompt.')
        setStatus('')
      }
    } finally {
      if (request === generationRef.current && openRef.current) setGenerating(false)
    }
  }

  const handleStart = async (event: FormEvent) => {
    event.preventDefault()
    if (starting || generating || !prompt.trim()) {
      if (!prompt.trim()) setError('A campaign prompt is required.')
      return
    }
    if (prompt.length > PROMPT_MAX) {
      setError(`Campaign prompt must be ${PROMPT_MAX.toLocaleString()} characters or fewer.`)
      return
    }
    setError('')
    setStatus(pendingSessionId ? 'Retrying opening…' : 'Starting campaign…')
    setStarting(true)
    try {
      await onStart({
        prompt,
        selected_entity_ids: [...selectedIds],
      })
      setStatus(pendingSessionId ? 'Opening retained.' : 'Campaign ready.')
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to start campaign.')
      setStatus('')
    } finally {
      setStarting(false)
    }
  }

  return (
    <div className="modal-backdrop" onClick={closeModal}>
      <div
        className="modal panel new-campaign"
        role="dialog"
        aria-modal="true"
        aria-label="New Campaign"
        onClick={(event) => event.stopPropagation()}
      >
        <header className="modal-header">
          <span className="modal-icon" aria-hidden="true">✦</span>
          <h2>New Campaign</h2>
          <button
            type="button"
            className="ghost modal-close"
            onClick={closeModal}
            aria-label="Close"
          >
            ✕
          </button>
        </header>

        {character && (
          <p className="new-campaign-character" aria-label="Current character">
            <strong>{character.identity.name}</strong>
            {' · '}{characterSummary}
          </p>
        )}

        <form className="new-campaign-form" onSubmit={handleStart}>
          <label htmlFor="campaign-prompt">Campaign prompt</label>
          <textarea
            className="new-campaign-prompt"
            id="campaign-prompt"
            aria-label="Campaign prompt"
            value={prompt}
            maxLength={PROMPT_MAX}
            disabled={locked}
            onChange={(event) => {
              setPrompt(event.target.value)
              if (error) setError('')
            }}
            placeholder="Describe the adventure you want to begin"
          />

          <button
            type="button"
            className="ghost new-campaign-generate"
            aria-label="Generate prompt"
            disabled={locked || generating || starting}
            onClick={() => void handleGenerate()}
          >
            {generating ? 'Generating…' : 'Generate prompt'}
          </button>

          <fieldset className="new-campaign-entities" disabled={locked}>
            <legend>World entities</legend>
            {canonEntities.length === 0 ? (
              <p className="new-campaign-empty">No canon entities yet.</p>
            ) : (
              canonEntities.map((entity) => {
                const checked = selectedIds.includes(entity.id)
                const uncheckedLimitReached = !checked && selectedIds.length >= SELECTION_MAX
                return (
                  <label key={entity.id} className="new-campaign-entity">
                    <input
                      type="checkbox"
                      checked={checked}
                      disabled={locked || uncheckedLimitReached}
                      onChange={() => toggleEntity(entity.id)}
                    />
                    <span>{entity.name}</span>
                    <small>{entity.kind}</small>
                  </label>
                )
              })
            )}
          </fieldset>

          {status && (
            <div className="new-campaign-status" role="status" aria-live="polite">
              {status}
            </div>
          )}
          {error && (
            <div className="new-campaign-error" role="alert">
              {error}
            </div>
          )}

          <div className="new-campaign-actions">
            <button type="button" className="ghost" onClick={closeModal}>
              Cancel
            </button>
            <button type="submit" className="button" disabled={starting || generating}>
              {starting
                ? (locked ? 'Retrying…' : 'Starting…')
                : (locked ? 'Retry opening' : 'Start Campaign')}
            </button>
          </div>
        </form>
      </div>
    </div>
  )
}
