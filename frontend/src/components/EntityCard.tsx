import type { CSSProperties } from 'react'
import type { EntityKind, EntityStatus, WorldEntity } from '../types'

export interface EntityCardProps {
  entity: WorldEntity
  labelId: string
  cardId: string
  position: { top: number; left: number }
  onClose: () => void
  onOpenWorldBuilder?: () => void
}

const KIND_LABELS: Record<EntityKind, string> = {
  npc: 'NPC',
  place: 'Place',
  faction: 'Faction',
  quest: 'Quest',
  item: 'Item',
  other: 'Other',
}

const STATUS_LABELS: Record<EntityStatus, string> = {
  canon: 'Canon',
  pending: 'Pending',
  rejected: 'Rejected',
}

export function EntityCard({
  entity,
  labelId,
  cardId,
  position,
  onClose,
  onOpenWorldBuilder,
}: EntityCardProps) {
  const style: CSSProperties = {
    position: 'fixed',
    top: position.top,
    left: position.left,
  }

  return (
    <section
      id={cardId}
      role="region"
      aria-labelledby={labelId}
      className="entity-card"
      style={style}
    >
      <header className="entity-card-header">
        <h3 id={labelId}>{entity.name}</h3>
        <button type="button" className="button" aria-label="Close entity card" onClick={onClose}>
          ×
        </button>
      </header>
      <dl className="entity-card-details">
        <dt>Kind</dt>
        <dd>{KIND_LABELS[entity.kind]}</dd>
        <dt>Status</dt>
        <dd>{STATUS_LABELS[entity.status]}</dd>
      </dl>
      <div className="entity-card-aliases">
        <strong>Aliases</strong>
        {entity.aliases.length > 0 ? (
          <ul>
            {entity.aliases.map((alias) => (
              <li key={alias}>{alias}</li>
            ))}
          </ul>
        ) : (
          <span>No aliases</span>
        )}
      </div>
      <div className="entity-card-notes">
        <strong>Lore notes</strong>
        <p>{entity.notes.trim() ? entity.notes : 'No lore notes'}</p>
      </div>
      {onOpenWorldBuilder ? (
        <button type="button" className="ghost" onClick={onOpenWorldBuilder}>
          Open in World Builder
        </button>
      ) : null}
    </section>
  )
}
