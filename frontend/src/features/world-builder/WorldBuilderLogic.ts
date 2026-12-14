import type { EntityKind, EntityStatus, WorldEntity } from "../../types";
import type { EntityFormDraft, ValidatedEntityPayload } from "./types";

export const KIND_OPTIONS: { value: EntityKind; label: string }[] = [
  { value: "npc", label: "NPC" },
  { value: "place", label: "Place" },
  { value: "faction", label: "Faction" },
  { value: "quest", label: "Quest" },
  { value: "item", label: "Item" },
  { value: "other", label: "Other" },
];

export const KIND_LABELS: Record<EntityKind, string> = {
  npc: "NPC",
  place: "Place",
  faction: "Faction",
  quest: "Quest",
  item: "Item",
  other: "Other",
};

export const NAME_MAX = 120;
export const ALIASES_MAX = 20;
export const ALIAS_MAX = 60;
export const NOTES_MAX = 1000;
export const NOTES_HINT_THRESHOLD = 600;

export function createEmptyDraft(sessionId: string | null): EntityFormDraft {
  return {
    name: "",
    kind: "npc",
    aliases: "",
    notes: "",
    status: "canon",
    isGlobal: !sessionId,
  };
}

export function createEditDraft(
  entity: WorldEntity,
  presetStatus?: EntityStatus,
): EntityFormDraft {
  return {
    name: entity.name,
    kind: entity.kind,
    aliases: entity.aliases.join(", "),
    notes: entity.notes,
    status: presetStatus ?? entity.status,
    isGlobal: entity.session_id === null,
  };
}

export function parseAliases(raw: string): {
  aliases: string[];
  error: string | null;
} {
  const parts = raw
    .split(",")
    .map((part) => part.trim())
    .filter(Boolean);

  const seen = new Set<string>();
  const deduped: string[] = [];

  for (const item of parts) {
    if (item.length > ALIAS_MAX) {
      return {
        aliases: [],
        error: `Alias "${item.slice(0, 24)}…" exceeds ${ALIAS_MAX} characters.`,
      };
    }
    const key = item.toLowerCase();
    if (!seen.has(key)) {
      seen.add(key);
      deduped.push(item);
    }
  }

  if (deduped.length > ALIASES_MAX) {
    return {
      aliases: [],
      error: `Maximum of ${ALIASES_MAX} aliases allowed per entry.`,
    };
  }

  return { aliases: deduped, error: null };
}

export function validateEntityDraft(draft: EntityFormDraft): {
  payload: ValidatedEntityPayload | null;
  error: string | null;
} {
  const trimmedName = draft.name.trim();
  if (!trimmedName) {
    return { payload: null, error: "Name is required." };
  }
  if (trimmedName.length > NAME_MAX) {
    return {
      payload: null,
      error: `Name must be ${NAME_MAX} characters or fewer.`,
    };
  }

  const { aliases, error: aliasError } = parseAliases(draft.aliases);
  if (aliasError) {
    return { payload: null, error: aliasError };
  }

  const trimmedNotes = draft.notes.trim();
  if (trimmedNotes.length > NOTES_MAX) {
    return {
      payload: null,
      error: `Notes must be ${NOTES_MAX} characters or fewer.`,
    };
  }

  return {
    payload: {
      name: trimmedName,
      kind: draft.kind,
      aliases,
      notes: trimmedNotes,
    },
    error: null,
  };
}

export function partitionEntitiesByStatus(entities: WorldEntity[]): {
  pending: WorldEntity[];
  canon: WorldEntity[];
  rejected: WorldEntity[];
} {
  const pending: WorldEntity[] = [];
  const canon: WorldEntity[] = [];
  const rejected: WorldEntity[] = [];

  for (const entity of entities) {
    if (entity.status === "pending") {
      pending.push(entity);
    } else if (entity.status === "canon") {
      canon.push(entity);
    } else {
      rejected.push(entity);
    }
  }

  return { pending, canon, rejected };
}

export function filterLoreEntities(
  canon: WorldEntity[],
  rejected: WorldEntity[],
  options: {
    showRejected: boolean;
    kindFilter: EntityKind | "all";
    searchQuery: string;
  },
): WorldEntity[] {
  const pool = options.showRejected ? [...canon, ...rejected] : canon;
  const query = options.searchQuery.trim().toLowerCase();

  return pool.filter((entity) => {
    if (options.kindFilter !== "all" && entity.kind !== options.kindFilter) {
      return false;
    }
    if (!query) return true;
    const haystack = [entity.name, ...entity.aliases, entity.notes]
      .join(" ")
      .toLowerCase();
    return haystack.includes(query);
  });
}
