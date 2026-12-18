import type {
  ClassCatalogEntry,
  Creature,
  Rule,
  Species,
  Weapon,
} from "../../types";
import { getSpeciesGroupKey, SPECIES_GROUPS } from "./compendiumBrowserLogic";
import type { CompendiumDomain, CompendiumEntry } from "./types";

export const RULES_BUCKET_MAX = 40;

export interface NavigatorGroup {
  key: string;
  label: string | null;
  items: CompendiumEntry[];
}

function sorted(items: CompendiumEntry[]): CompendiumEntry[] {
  return [...items].sort((left, right) => left.name.localeCompare(right.name));
}

function editionGroupKey(
  entry: Species | Rule,
): "5.5e" | "5e" | "third-party" | "other" {
  return entry.third_party
    ? "third-party"
    : entry.edition === null
      ? "other"
      : entry.edition;
}

function editionGroups(items: (Species | Rule)[]): NavigatorGroup[] {
  const definitions = [
    ...SPECIES_GROUPS,
    { key: "other", heading: "Other" },
  ] as const;

  return definitions
    .map(({ key, heading }) => ({
      key,
      label: heading,
      items: sorted(items.filter((item) => editionGroupKey(item) === key)),
    }))
    .filter((group) => group.items.length > 0);
}

function structuredGroups(
  items: (Weapon | Creature)[],
  field: "damage_type" | "type",
): NavigatorGroup[] {
  const buckets = new Map<string, CompendiumEntry[]>();

  for (const item of items) {
    const rawValue = item[field];
    const key = typeof rawValue === "string" ? rawValue.trim().toLowerCase() : "";
    const bucketKey = key || "other";
    const bucket = buckets.get(bucketKey);
    if (bucket) {
      bucket.push(item);
    } else {
      buckets.set(bucketKey, [item]);
    }
  }

  const groups = [...buckets].map(([key, entries]) => ({
    key,
    label: key === "other" ? "Other" : `${key[0].toUpperCase()}${key.slice(1)}`,
    items: sorted(entries),
  }));

  return groups.sort((left, right) => {
    if (left.key === "other") return 1;
    if (right.key === "other") return -1;
    return left.label!.localeCompare(right.label!);
  });
}

function classGroups(
  visible: ClassCatalogEntry[],
  all: ClassCatalogEntry[],
): NavigatorGroup[] {
  const bySourceKey = new Map(all.map((entry) => [entry.source_key, entry]));
  const buckets = new Map<string, { label: string; rootId: string | null; items: CompendiumEntry[] }>();

  for (const entry of visible) {
    const parent = entry.subclass_of ? bySourceKey.get(entry.subclass_of.key) : undefined;
    const key = parent
      ? parent.source_key
      : entry.subclass_of
        ? entry.subclass_of.key
        : entry.source_key;
    const label = parent
      ? parent.name
      : entry.subclass_of
        ? entry.subclass_of.name
        : entry.name;
    const rootId = parent ? parent.id : entry.subclass_of ? null : entry.id;

    const bucket = buckets.get(key);
    if (bucket) {
      bucket.items.push(entry);
    } else {
      buckets.set(key, { label, rootId, items: [entry] });
    }
  }

  return [...buckets.entries()]
    .map(([key, { label, rootId, items }]) => ({
      key,
      label,
      items: items.sort((left, right) => {
        if (rootId && left.id === rootId) return -1;
        if (rootId && right.id === rootId) return 1;
        return left.name.localeCompare(right.name);
      }),
    }))
    .sort((left, right) => left.label.localeCompare(right.label));
}

function ruleInitialGroups(items: Rule[]): NavigatorGroup[] {
  const buckets = new Map<string, CompendiumEntry[]>();

  for (const item of items) {
    const first = item.name.trim().charAt(0).toUpperCase();
    const key = /^[A-Z]$/.test(first) ? first.toLowerCase() : "#";
    const bucket = buckets.get(key);
    if (bucket) {
      bucket.push(item);
    } else {
      buckets.set(key, [item]);
    }
  }

  return [...buckets]
    .map(([key, entries]) => ({
      key: key === "#" ? "#" : key.toUpperCase(),
      label: key === "#" ? "#" : key.toUpperCase(),
      items: sorted(entries),
    }))
    .sort((left, right) => {
      if (left.key === "#") return -1;
      if (right.key === "#") return 1;
      return left.label!.localeCompare(right.label!);
    });
}

export function buildNavigatorGroups(
  domain: CompendiumDomain,
  visible: CompendiumEntry[],
  all: CompendiumEntry[] = visible,
): NavigatorGroup[] {
  if (visible.length === 0) return [];

  switch (domain) {
    case "species": {
      const items = visible as Species[];
      const grouped = editionGroups(items);
      return grouped.map((group) => ({
        ...group,
        items: group.items.filter(
          (item) =>
            group.key === "other"
              ? getSpeciesGroupKey(item as Species) === null
              : getSpeciesGroupKey(item as Species) === group.key,
        ),
      }));
    }
    case "classes":
      return classGroups(visible as ClassCatalogEntry[], all as ClassCatalogEntry[]);
    case "weapons":
      return structuredGroups(visible as Weapon[], "damage_type");
    case "creatures":
      return structuredGroups(visible as Creature[], "type");
    case "rules": {
      const items = visible as Rule[];
      const fullGroups = editionGroups(all as Rule[]);
      return fullGroups.some((group) => group.items.length > RULES_BUCKET_MAX)
        ? ruleInitialGroups(items)
        : editionGroups(items);
    }
    case "backgrounds":
    case "armor":
    case "conditions":
    case "feats":
    case "magicitems":
    case "sections":
    case "spells":
      return [
        {
          key: domain,
          label: null,
          items: sorted(visible),
        },
      ];
  }
}

export function summarizeEntry(
  domain: CompendiumDomain,
  entry: CompendiumEntry,
  _all: CompendiumEntry[] = [],
): string {
  switch (domain) {
    case "species": {
      const species = entry as Species;
      if (species.residual?.is_subspecies && species.residual.subspecies_of) {
        return `Subspecies of ${species.residual.subspecies_of}`;
      }
      return species.residual?.is_subspecies ? "Subspecies" : "";
    }
    case "classes": {
      const classEntry = entry as ClassCatalogEntry;
      if (classEntry.hit_dice) return `Hit die: ${classEntry.hit_dice}`;
      if (classEntry.subclass_of) return `Subclass of ${classEntry.subclass_of.name}`;
      return "";
    }
    case "weapons": {
      const weapon = entry as Weapon;
      return [weapon.damage_dice?.trim(), weapon.damage_type?.trim()]
        .filter(Boolean)
        .join(", ");
    }
    case "creatures": {
      const creature = entry as Creature;
      return `CR ${creature.cr}, ${creature.size}`;
    }
    case "rules":
      return (entry as Rule).source;
    case "backgrounds": {
        const bg = entry as { source?: string | null; publisher?: string | null };
        return bg.source?.trim() || bg.publisher?.trim() || "";
      }
    case "armor":
    case "conditions":
    case "feats":
    case "magicitems":
    case "sections":
    case "spells":
      return "";
  }
}
