import { isCharacter, type Character } from '../../../shared/lib/character'
import type { CharacterResp } from '../../../types'

interface RosterDetailViewProps {
  selected: CharacterResp
  activeId: string | null
  canManage: boolean
  onBack: () => void
  onSelect?: (character: Character) => void
  onEdit: (character: Character) => void
}

export function RosterDetailView({
  selected,
  activeId,
  canManage,
  onBack,
  onSelect,
  onEdit,
}: RosterDetailViewProps) {
  const level = selected.progression.classes.reduce(
    (total, entry) => total + entry.level,
    0,
  )
  const primaryClass = selected.progression.classes[0]?.class_slug ?? ''

  return (
    <section>
      <div className="roster-detail-actions">
        <button type="button" className="ghost" onClick={onBack}>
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
              onClick={() => onEdit(selected)}
            >
              Edit Sheet
            </button>
          </>
        ) : null}
      </div>
      <section data-character-summary>
        <h3>{selected.identity.name}</h3>
        <p>
          Level {level}
          {selected.identity.species_slug ? ` · ${selected.identity.species_slug}` : ''}
          {primaryClass ? ` ${primaryClass}` : ''}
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
  )
}
