import { useCallback, useEffect, useRef, useState } from 'react'
import {
  createCharacter,
  deleteCharacter,
  listCharacters,
  updateCharacter,
} from '../../shared/lib/api'
import { isCharacter, newCharacter, type Character } from '../../shared/lib/character'
import type { CharacterResp } from '../../types'
import { CharacterEditor } from './editor/CharacterEditor'

interface CharacterRosterModalProps {
  open: boolean
  onClose: () => void
  activeId?: string | null
  onSelect?: (character: Character) => void
  onCharacterSaved?: (character: Character) => void
  onCharacterDeleted?: (characterId: string) => void
  manageable?: boolean
  initialCreate?: boolean
}

export function CharacterRosterModal({
  open,
  onClose,
  activeId = null,
  onSelect,
  onCharacterSaved,
  onCharacterDeleted,
  manageable = false,
  initialCreate = false,
}: CharacterRosterModalProps) {
  const [characters, setCharacters] = useState<CharacterResp[] | null>(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [mutationError, setMutationError] = useState<string | null>(null)
  const [selectedId, setSelectedId] = useState<string | null>(null)
  const [editing, setEditing] = useState<{ character: Character; existing: boolean } | null>(null)
  const requestId = useRef(0)
  const openRef = useRef(open)
  const loadedForOpen = useRef(false)
  const rowRefs = useRef(new Map<string, HTMLButtonElement>())
  const focusAfterInspection = useRef<string | null>(null)
  openRef.current = open

  const canManage = manageable || Boolean(onSelect || onCharacterSaved || onCharacterDeleted)

  const loadRoster = useCallback(async () => {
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
  }, [])

  useEffect(() => {
    if (!open) {
      loadedForOpen.current = false
      requestId.current += 1
      setCharacters(null)
      setLoading(false)
      setError(null)
      setMutationError(null)
      setSelectedId(null)
      setEditing(null)
      focusAfterInspection.current = null
      return
    }

    if (loadedForOpen.current) return
    loadedForOpen.current = true
    if (initialCreate && canManage) {
      setEditing({ character: newCharacter(), existing: false })
    }
    void loadRoster()
  }, [open, loadRoster, initialCreate, canManage])

  useEffect(() => {
    if (!open || editing !== null) return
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
  }, [open, selectedId, editing, onClose])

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

  const handlePersistCharacter = async (draft: Character) => {
    if (!editing) return
    setMutationError(null)
    try {
      const saved = editing.existing
        ? await updateCharacter(draft.id, draft)
        : await createCharacter(draft)
      setCharacters((current) => {
        const list = current ?? []
        const exists = list.some((item) => item.id === saved.id)
        return exists
          ? list.map((item) => (item.id === saved.id ? saved : item))
          : [...list, saved].sort((a, b) => a.id.localeCompare(b.id))
      })
      setEditing(null)
      if (isCharacter(saved)) {
        onCharacterSaved?.(saved)
      }
    } catch (cause) {
      setMutationError(cause instanceof Error ? cause.message : 'Unable to save character')
    }
  }

  const handleRemoveCharacter = async (candidate: CharacterResp) => {
    setMutationError(null)
    try {
      await deleteCharacter(candidate.id)
      setCharacters((current) =>
        current ? current.filter((item) => item.id !== candidate.id) : current,
      )
      if (selectedId === candidate.id) {
        setSelectedId(null)
      }
      onCharacterDeleted?.(candidate.id)
    } catch (cause) {
      setMutationError(cause instanceof Error ? cause.message : 'Unable to delete character')
    }
  }

  const title = editing
    ? (editing.existing ? `Edit ${editing.character.identity.name || 'Character'}` : 'New Character')
    : selected
      ? selected.identity.name
      : 'Character Roster'

  return (
    <div
      className="modal-backdrop"
      onClick={() => {
        if (!editing) onClose()
      }}
    >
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
          <h2>{title}</h2>
          <button type="button" className="ghost modal-close" onClick={onClose} aria-label="Close">
            ✕
          </button>
        </header>

        {mutationError ? (
          <p className="empty-state" role="alert">{mutationError}</p>
        ) : null}

        {editing ? (
          <div className="modal-scroll scroll-area">
            <CharacterEditor
              initialCharacter={editing.character}
              existing={editing.existing}
              onCancel={() => {
                setMutationError(null)
                setEditing(null)
              }}
              onSave={(draft) => {
                void handlePersistCharacter(draft)
              }}
            />
          </div>
        ) : (
          <>
            <div className="modal-scroll scroll-area">
              {loading ? (
                <p className="empty-state" role="status">Loading character roster…</p>
              ) : error !== null ? (
                <div>
                  <p className="empty-state" role="alert">{error}</p>
                  <button type="button" className="button" onClick={() => void loadRoster()}>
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
                        <li
                          key={candidate.id}
                          className={`roster-row ${candidate.id === activeId ? 'active' : ''}`}
                        >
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
                            {candidate.id === activeId ? (
                              <span className="roster-active-tag">At the table</span>
                            ) : null}
                          </button>
                          {canManage && isCharacter(candidate) ? (
                            <>
                              {onSelect && candidate.id !== activeId ? (
                                <button
                                  type="button"
                                  className="ghost"
                                  onClick={() => onSelect(candidate)}
                                  title="Bring to the table"
                                  aria-label={`Bring ${candidate.identity.name} to table`}
                                >
                                  ▶
                                </button>
                              ) : null}
                              <button
                                type="button"
                                className="ghost"
                                onClick={() => setEditing({ character: candidate, existing: true })}
                                title="Edit character"
                                aria-label={`Edit ${candidate.identity.name}`}
                              >
                                ✎
                              </button>
                              <button
                                type="button"
                                className="ghost roster-delete"
                                onClick={() => void handleRemoveCharacter(candidate)}
                                title="Delete character"
                                aria-label={`Delete ${candidate.identity.name}`}
                              >
                                🗑
                              </button>
                            </>
                          ) : null}
                        </li>
                      ))}
                    </ul>
                  </div>
                  {selected ? (
                    <section>
                      <div className="roster-detail-actions">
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
                        {canManage && isCharacter(selected) ? (
                          <>
                            {onSelect && selected.id !== activeId ? (
                              <button
                                type="button"
                                className="button"
                                onClick={() => onSelect(selected)}
                              >
                                Bring to Table
                              </button>
                            ) : null}
                            <button
                              type="button"
                              className="ghost"
                              onClick={() => setEditing({ character: selected, existing: true })}
                            >
                              Edit Sheet
                            </button>
                          </>
                        ) : null}
                      </div>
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
            {canManage ? (
              <footer className="modal-actions">
                <span className="roster-count">
                  {(characters?.length ?? 0)} {(characters?.length ?? 0) === 1 ? 'hero' : 'heroes'}
                </span>
                <button
                  type="button"
                  className="button"
                  onClick={() => setEditing({ character: newCharacter(), existing: false })}
                >
                  New Character
                </button>
              </footer>
            ) : null}
          </>
        )}
      </div>
    </div>
  )
}
