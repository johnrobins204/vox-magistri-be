import type { Character } from "../../shared/lib/character";
import type { CampaignNote, EntityKind, WorldEntity } from "../../types";
import type {
  CampaignNoteExplorerNode,
  ExplorerNode,
  ReferenceExplorerNode,
} from "./types";

const KIND_LABELS: Record<EntityKind, string> = {
  npc: "NPCs",
  place: "Places",
  faction: "Factions",
  quest: "Quests",
  item: "Items",
  other: "Other",
};

export const CAMPAIGN_PROMPT_MAX = 8000;
export const CAMPAIGN_SELECTION_MAX = 12;

export function buildCampaignExplorerNodes(
  entities: WorldEntity[],
  includeRejected = false,
): ExplorerNode[] {
  const groups = new Map<EntityKind, WorldEntity[]>();

  for (const entity of entities) {
    if (!includeRejected && entity.status === "rejected") continue;
    const existing = groups.get(entity.kind) ?? [];
    existing.push(entity);
    groups.set(entity.kind, existing);
  }

  return Array.from(groups.entries()).map(([entityKind, members]) => ({
    kind: "section",
    key: `kind:${entityKind}`,
    entityKind,
    label: KIND_LABELS[entityKind],
    children: members.map((entity) => ({
      kind: "entity",
      key: `entity:${entity.id}`,
      entity,
      status: entity.status,
    })),
  }));
}

export function searchCampaignExplorerNodes(
  nodes: ExplorerNode[],
  query: string,
): ExplorerNode[] {
  const trimmed = query.trim().toLowerCase();
  if (!trimmed) return nodes;

  const matches: ExplorerNode[] = [];
  for (const node of nodes) {
    if (node.kind !== "section") {
      const haystack = [
        node.entity.name,
        ...node.entity.aliases,
        node.entity.notes,
      ]
        .join(" ")
        .toLowerCase();
      if (haystack.includes(trimmed)) matches.push(node);
      continue;
    }

    const children = node.children.filter((entity) => {
      const haystack = [
        entity.entity.name,
        ...entity.entity.aliases,
        entity.entity.notes,
      ]
        .join(" ")
        .toLowerCase();
      return haystack.includes(trimmed);
    });
    if (children.length) matches.push({ ...node, children });
  }
  return matches;
}

export function buildCampaignNoteNodes(
  notes: CampaignNote[],
): CampaignNoteExplorerNode[] {
  return notes.map((note) => ({
    kind: "note",
    key: `note:${note.id}`,
    note,
  }));
}

export function searchCampaignNotes(
  notes: CampaignNote[],
  query: string,
): CampaignNote[] {
  const trimmed = query.trim().toLowerCase();
  if (!trimmed) return notes;
  return notes.filter((note) =>
    `${note.title} ${note.content}`.toLowerCase().includes(trimmed),
  );
}

export const REFERENCE_NODES: ReferenceExplorerNode[] = [
  {
    kind: "reference",
    key: "reference:rules",
    catalog: "rules",
    label: "Rules",
  },
  {
    kind: "reference",
    key: "reference:creatures",
    catalog: "creatures",
    label: "Creatures",
  },
];

export function summarizeCampaignCharacter(character: Character | null): {
  summary: string;
  initialBrief: string;
} {
  if (!character) return { summary: "", initialBrief: "" };
  const characterLevel = character.progression.classes.reduce(
    (total, entry) => total + entry.level,
    0,
  );
  const primaryClass = character.progression.classes[0]?.class_slug ?? "";
  const descriptor = [character.identity.species_slug, primaryClass]
    .filter(Boolean)
    .join(" ");
  const summary = [
    `Level ${characterLevel}`,
    character.identity.species_slug,
    primaryClass,
  ]
    .filter(Boolean)
    .join(" ");
  const initialBrief = `A new adventure for ${character.identity.name}, level ${characterLevel}${descriptor ? ` ${descriptor}` : ""}.`;
  return { summary, initialBrief };
}
