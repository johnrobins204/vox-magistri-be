import type { CampaignNote, EntityKind, WorldEntity } from '../../types'

export type ExplorerNode =
  | {
      kind: 'section'
      key: `kind:${EntityKind}`
      entityKind: EntityKind
      label: string
      children: EntityExplorerNode[]
    }
  | EntityExplorerNode

export type EntityExplorerNode = {
  kind: 'entity'
  key: `entity:${string}`
  entity: WorldEntity
  status: WorldEntity['status']
}

export type CampaignNoteExplorerNode = {
  kind: 'note'
  key: `note:${string}`
  note: CampaignNote
}

export type ReferenceExplorerNode = {
  kind: 'reference'
  key: 'reference:rules' | 'reference:creatures'
  catalog: 'rules' | 'creatures'
  label: string
}

const KIND_LABELS: Record<EntityKind, string> = {
  npc: 'NPCs',
  place: 'Places',
  faction: 'Factions',
  quest: 'Quests',
  item: 'Items',
  other: 'Other',
}

export function buildCampaignExplorerNodes(
  entities: WorldEntity[],
  includeRejected = false,
): ExplorerNode[] {
  const groups = new Map<EntityKind, WorldEntity[]>()

  for (const entity of entities) {
    if (!includeRejected && entity.status === 'rejected') continue
    const existing = groups.get(entity.kind) ?? []
    existing.push(entity)
    groups.set(entity.kind, existing)
  }

  return Array.from(groups.entries()).map(([entityKind, members]) => ({
    kind: 'section',
    key: `kind:${entityKind}`,
    entityKind,
    label: KIND_LABELS[entityKind],
    children: members.map((entity) => ({
      kind: 'entity',
      key: `entity:${entity.id}`,
      entity,
      status: entity.status,
    })),
  }))
}

export function searchCampaignExplorerNodes(
  nodes: ExplorerNode[],
  query: string,
): ExplorerNode[] {
  const trimmed = query.trim().toLowerCase()
  if (!trimmed) return nodes

  const matches: ExplorerNode[] = []
  for (const node of nodes) {
    if (node.kind !== 'section') {
      const haystack = [
        node.entity.name,
        ...node.entity.aliases,
        node.entity.notes,
      ].join(' ').toLowerCase()
      if (haystack.includes(trimmed)) matches.push(node)
      continue
    }

    const children = node.children.filter((entity) => {
      const haystack = [
        entity.entity.name,
        ...entity.entity.aliases,
        entity.entity.notes,
      ].join(' ').toLowerCase()
      return haystack.includes(trimmed)
    })
    if (children.length) matches.push({ ...node, children })
  }
  return matches
}

export function buildCampaignNoteNodes(notes: CampaignNote[]): CampaignNoteExplorerNode[] {
  return notes.map((note) => ({
    kind: 'note',
    key: `note:${note.id}`,
    note,
  }))
}

export function searchCampaignNotes(
  notes: CampaignNote[],
  query: string,
): CampaignNote[] {
  const trimmed = query.trim().toLowerCase()
  if (!trimmed) return notes
  return notes.filter((note) =>
    `${note.title} ${note.content}`.toLowerCase().includes(trimmed),
  )
}

export const REFERENCE_NODES: ReferenceExplorerNode[] = [
  { kind: 'reference', key: 'reference:rules', catalog: 'rules', label: 'Rules' },
  { kind: 'reference', key: 'reference:creatures', catalog: 'creatures', label: 'Creatures' },
]
