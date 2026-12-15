import type { EntityKind, EntityStatus } from "../../types";

export const ENTITY_KIND_LABELS: Record<EntityKind, string> = {
  npc: "NPC",
  place: "Place",
  faction: "Faction",
  quest: "Quest",
  item: "Item",
  other: "Other",
};

export const ENTITY_STATUS_LABELS: Record<EntityStatus, string> = {
  canon: "Canon",
  pending: "Pending",
  rejected: "Rejected",
};
