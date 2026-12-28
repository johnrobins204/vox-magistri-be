import { isCharacter, newCharacter, type Character } from '../../shared/lib/character'
import type { CharacterResp } from '../../types'
import { CharacterEditor } from './editor/CharacterEditor'
import { RosterDetailView } from './roster/RosterDetailView'
import { useRosterModal } from './roster/useRosterModal'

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
  const canManage = manageable || Boolean(onSelect || onCharacterSaved || onCharacterDeleted)
  const {
    characters,
    loading,
    error,
    mutationError,
    setMutationError,
    selectedId,
    setSelectedId,
    editing,
    setEditing,
    rowRefs,
    loadRoster,
    backToRoster,
    handlePersistCharacter,
    handleRemoveCharacter,
  } = useRosterModal({
    open,
    onClose,
    onCharacterSaved,
    onCharacterDeleted,
    canManage,
    initialCreate,
  })

  if (!open) return null

  const selected: CharacterResp | undefined = selectedId === null
    ? undefined
    : characters?.find((candidate) => candidate.id === selectedId)

  const getTitle = () => {
    if (editing) {
      return editing.existing
        ? `Edit ${editing.character.identity.name || 'Character'}`
        : 'New Character'
    }
    return selected ? selected.identity.name : 'Character Roster'
  }
  const title = getTitle()

  const renderRosterContent = () => {
    if (loading) {
      return <p className="empty-state" role="status">Loading character roster…</p>
    }
    if (error !== null) {
      return (
        <div>
          <p className="empty-state" role="alert">{error}</p>
          <button type="button" className="button" onClick={() => void loadRoster()}>
            Retry
          </button>
        </div>
      )
    }
    if (characters?.length === 0) {
      return <p className="empty-state">No characters in this roster.</p>
    }
    return (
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
                    <RosterDetailView
                      selected={selected}
                      activeId={activeId}
                      canManage={canManage}
                      onBack={() => backToRoster(selected.id)}
                      onSelect={onSelect}
                      onEdit={(character) => setEditing({ character, existing: true })}
                    />
                  ) : null}
      </>
    )
  }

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
              {renderRosterContent()}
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
