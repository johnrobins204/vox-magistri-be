import { useEffect, useRef, useState } from 'react'
import { listCharacters } from '../../shared/lib/api'
import type { CharacterResp } from '../../types'

interface CharacterRosterModalProps {
  open: boolean
  onClose: () => void
}

export function CharacterRosterModal({ open, onClose }: CharacterRosterModalProps) {
  const [characters, setCharacters] = useState<CharacterResp[] | null>(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [selectedId, setSelectedId] = useState<string | null>(null)
  const requestId = useRef(0)
  const openRef = useRef(open)
  const loadedForOpen = useRef(false)
  const rowRefs = useRef(new Map<string, HTMLButtonElement>())
  const focusAfterInspection = useRef<string | null>(null)
  openRef.current = open

  const loadCharacters = async () => {
    const currentRequest = ++requestId.current
    setLoading(true)
    setError(null)
    setCharacters(null)
    setSelectedId(null)

    try {
      const response = await listCharacters()
      if (openRef.current && currentRequest === requestId.current) {
        setCharacters(response.characters)
        setLoading(false)
      }
    } catch (cause) {
      if (openRef.current && currentRequest === requestId.current) {
        setError(cause instanceof Error ? cause.message : 'Unable to load character roster')
        setLoading(false)
      }
    }
  }

  useEffect(() => {
    if (!open) {
      loadedForOpen.current = false
      requestId.current += 1
      setCharacters(null)
      setLoading(false)
      setError(null)
      setSelectedId(null)
      focusAfterInspection.current = null
      return
    }

    if (loadedForOpen.current) return
    loadedForOpen.current = true
    void loadCharacters()
    // The closed-to-open transition is the only automatic reload trigger.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [open])

  useEffect(() => {
    if (!open) return
    const onEscape = (event: KeyboardEvent) => {
      if (event.key !== 'Escape') return
      if (selectedId !== null) {
        focusAfterInspection.current = selectedId
        setSelectedId(null)
      } else {
        onClose()
      }
    }
    document.addEventListener('keydown', onEscape)
    return () => document.removeEventListener('keydown', onEscape)
  }, [open, selectedId, onClose])

  useEffect(() => {
    if (selectedId !== null || focusAfterInspection.current === null) return
    rowRefs.current.get(focusAfterInspection.current)?.focus()
    focusAfterInspection.current = null
  }, [selectedId])

  if (!open) return null

  const selected = selectedId === null
    ? undefined
    : characters?.find((candidate) => candidate.id === selectedId)
  const selectedLevel = selected?.progression.classes.reduce(
    (total, entry) => total + entry.level,
    0,
  ) ?? 0
  const selectedPrimaryClass = selected?.progression.classes[0]?.class_slug ?? ''

  return (
    <div className="modal-backdrop" onClick={onClose}>
      <div
        className="modal panel creator"
        role="dialog"
        aria-modal="true"
        aria-label="Character Roster"
        onClick={(event) => event.stopPropagation()}
      >
        <header className="modal-header">
          <span className="modal-icon" aria-hidden="true">
            ⚔
          </span>
          <h2>{selected ? selected.identity.name : 'Character Roster'}</h2>
          <button type="button" className="ghost modal-close" onClick={onClose} aria-label="Close">
            ✕
          </button>
        </header>

        <div className="modal-scroll scroll-area">
          {loading ? (
            <p className="empty-state" role="status">Loading character roster…</p>
          ) : error !== null ? (
            <div>
              <p className="empty-state" role="alert">{error}</p>
              <button type="button" className="button" onClick={() => void loadCharacters()}>
                Retry
              </button>
            </div>
          ) : characters?.length === 0 ? (
            <p className="empty-state">No characters in this roster.</p>
          ) : (
            <>
              <div hidden={selected !== undefined}>
                <ul className="roster-list">
                  {characters?.map((candidate) => (
                    <li key={candidate.id} className="roster-row">
                      <button
                        ref={(element) => {
                          if (element) rowRefs.current.set(candidate.id, element)
                          else rowRefs.current.delete(candidate.id)
                        }}
                        type="button"
                        className="roster-main"
                        aria-label={`Inspect ${candidate.identity.name} (${candidate.id})`}
                        onClick={() => setSelectedId(candidate.id)}
                      >
                        <span className="roster-initial" aria-hidden="true">
                          {candidate.identity.name.charAt(0).toUpperCase() || '?'}
                        </span>
                        <span className="roster-text">
                          <span className="roster-name">{candidate.identity.name}</span>
                          <span className="roster-sub">
                            {candidate.id} · {candidate.ruleset}
                          </span>
                        </span>
                      </button>
                    </li>
                  ))}
                </ul>
              </div>
              {selected ? (
                <section>
                  <button
                    type="button"
                    className="ghost"
                    onClick={() => {
                      focusAfterInspection.current = selected.id
                      setSelectedId(null)
                    }}
                  >
                    Back to roster
                  </button>
                  <section data-character-summary>
                    <h3>{selected.identity.name}</h3>
                    <p>
                      Level {selectedLevel}
                      {selected.identity.species_slug ? ` · ${selected.identity.species_slug}` : ''}
                      {selectedPrimaryClass ? ` ${selectedPrimaryClass}` : ''}
                    </p>
                    <p>HP {selected.hit_points.current} / {selected.hit_points.maximum} · AC {selected.ac}</p>
                    <p>
                      STR {selected.abilities.strength} · DEX {selected.abilities.dexterity} ·
                      {' '}CON {selected.abilities.constitution} · INT {selected.abilities.intelligence} ·
                      {' '}WIS {selected.abilities.wisdom} · CHA {selected.abilities.charisma}
                    </p>
                    <p>{selected.conditions.join(', ')}</p>
                  </section>
                  <pre data-character-details>{JSON.stringify(selected, null, 2)}</pre>
                </section>
              ) : null}
            </>
          )}
        </div>
      </div>
    </div>
  )
}
