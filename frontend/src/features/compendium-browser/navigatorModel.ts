import type {
  ClassCatalogEntry,
  Creature,
  Rule,
  Species,
  Weapon,
} from "../../types";
import { getSpeciesGroupKey, SPECIES_GROUPS } from "./compendiumBrowserLogic";
import type { CompendiumDomain, CompendiumEntry } from "./types";

export type NavigatorItem = CompendiumEntry & {
  key: string;
  variants: CompendiumEntry[];
  current: CompendiumEntry;
};

export interface NavigatorGroup {
  key: string;
  label: string | null;
  items: NavigatorItem[];
}

const CANONICAL_DOCUMENTS = {
  "5e": { documentKey: "srd-2014", source: "5e 2014 Rules" },
  "5.5e": { documentKey: "srd-2024", source: "5e 2024 Rules" },
} as const;

const RULE_TOPIC_GROUPS = new Map<string, { key: string; label: string }>([
  ["actions-in-combat", { key: "combat", label: "Combat" }],
  ["attacking", { key: "combat", label: "Combat" }],
  ["combat", { key: "combat", label: "Combat" }],
  ["combat-sequence", { key: "combat", label: "Combat" }],
  ["mounted-combat", { key: "combat", label: "Combat" }],
  ["movement", { key: "combat", label: "Combat" }],
  ["damage-and-healing", { key: "combat", label: "Combat" }],
  ["abilities", { key: "characters", label: "Characters" }],
  ["alignment", { key: "characters", label: "Characters" }],
  ["backgrounds", { key: "characters", label: "Characters" }],
  ["create-your-character", { key: "characters", label: "Characters" }],
  ["inspiration", { key: "characters", label: "Characters" }],
  ["multiclassing", { key: "characters", label: "Characters" }],
  ["race", { key: "characters", label: "Characters" }],
  ["the-six-abilities", { key: "characters", label: "Characters" }],
  ["d20-tests", { key: "checks", label: "Checks and Rolls" }],
  ["proficiency", { key: "checks", label: "Checks and Rolls" }],
  ["between-adventures", { key: "exploration", label: "Exploration" }],
  ["environment", { key: "exploration", label: "Exploration" }],
  ["exploration", { key: "exploration", label: "Exploration" }],
  ["social-interaction", { key: "exploration", label: "Exploration" }],
  ["traps", { key: "exploration", label: "Exploration" }],
  ["armor", { key: "equipment", label: "Equipment" }],
  ["coins", { key: "equipment", label: "Equipment" }],
  ["expenses", { key: "equipment", label: "Equipment" }],
  ["mounts-and-vehicles", { key: "equipment", label: "Equipment" }],
  ["objects", { key: "equipment", label: "Equipment" }],
  ["weapons", { key: "equipment", label: "Equipment" }],
  ["magic-items", { key: "magic", label: "Magic" }],
  ["spellcasting", { key: "magic", label: "Magic" }],
  ["monsters", { key: "monsters", label: "Monsters" }],
  ["diseases", { key: "hazards", label: "Hazards and Conditions" }],
  ["madness", { key: "hazards", label: "Hazards and Conditions" }],
  ["poisons", { key: "hazards", label: "Hazards and Conditions" }],
  ["pantheons", { key: "cosmology", label: "Cosmology" }],
  ["planes", { key: "cosmology", label: "Cosmology" }],
]);

function sorted<T extends CompendiumEntry>(items: T[]): T[] {
  return [...items].sort((left, right) => left.name.localeCompare(right.name));
}

function normalizedName(name: string): string {
  return name
    .normalize("NFKC")
    .toLocaleLowerCase("en")
    .replace(/[^a-z0-9]+/g, " ")
    .trim();
}

function canonicalEdition(
  entry: CompendiumEntry,
): "5e" | "5.5e" | null {
  if (entry.third_party || (entry.edition !== "5e" && entry.edition !== "5.5e")) {
    return null;
  }
  const canonical = CANONICAL_DOCUMENTS[entry.edition];
  return entry.document_key === canonical.documentKey &&
    entry.source === canonical.source
    ? entry.edition
    : null;
}

function ruleTopic(entry: CompendiumEntry): string | null {
  const parts = entry.source_key.split("_");
  return parts.length >= 3 ? parts[1] : null;
}

function logicalIdentity(
  domain: CompendiumDomain,
  entry: CompendiumEntry,
): string | null {
  if (!canonicalEdition(entry)) return null;
  const name = normalizedName(entry.name);
  if (!name) return null;
  const topic =
    domain === "rules"
      ? RULE_TOPIC_GROUPS.get(ruleTopic(entry) ?? "")?.key ??
        `unmapped:${ruleTopic(entry) ?? ""}`
      : "";
  return `${domain}:${name}:${topic}`;
}

function editionOrder(entry: CompendiumEntry): number {
  if (entry.edition === "5.5e") return 0;
  if (entry.edition === "5e") return 1;
  return 2;
}

function variantOrder(left: CompendiumEntry, right: CompendiumEntry): number {
  return (
    editionOrder(left) - editionOrder(right) ||
    (left.document_key ?? "").localeCompare(right.document_key ?? "") ||
    left.source_key.localeCompare(right.source_key) ||
    left.id.localeCompare(right.id)
  );
}

function navigatorItem(
  key: string,
  current: CompendiumEntry,
  variants: CompendiumEntry[],
): NavigatorItem {
  const item = { ...current } as NavigatorItem;
  Object.defineProperties(item, {
    key: { value: key, enumerable: false },
    variants: { value: [...variants].sort(variantOrder), enumerable: false },
    current: { value: current, enumerable: false },
  });
  return item;
}

function logicalItems(
  domain: CompendiumDomain,
  visible: CompendiumEntry[],
  all: CompendiumEntry[],
): NavigatorItem[] {
  const records = new Map<string, CompendiumEntry>();
  for (const entry of all) records.set(entry.id, entry);
  for (const entry of visible) if (!records.has(entry.id)) records.set(entry.id, entry);

  const visibleIds = new Set(visible.map((entry) => entry.id));
  const candidates = new Map<string, CompendiumEntry[]>();
  for (const entry of records.values()) {
    const identity = logicalIdentity(domain, entry);
    if (!identity) continue;
    const matches = candidates.get(identity);
    if (matches) matches.push(entry);
    else candidates.set(identity, [entry]);
  }

  const variantToKey = new Map<string, string>();
  for (const [identity, entries] of candidates) {
    const editions = entries.map((entry) => canonicalEdition(entry));
    const ambiguous =
      editions.length !== new Set(editions).size ||
      !editions.includes("5e") ||
      !editions.includes("5.5e");
    if (!ambiguous) {
      for (const entry of entries) variantToKey.set(entry.id, identity);
    }
  }

  const projected = new Map<string, NavigatorItem>();
  for (const entry of records.values()) {
    const identity = variantToKey.get(entry.id);
    if (!identity) {
      if (visibleIds.has(entry.id)) {
        projected.set(`entry:${entry.id}`, navigatorItem(`entry:${entry.id}`, entry, [entry]));
      }
      continue;
    }

    const matches = candidates.get(identity)!;
    const visibleVariants = matches.filter((variant) =>
      visibleIds.has(variant.id),
    );
    if (visibleVariants.length === 0 || projected.has(identity)) continue;
    visibleVariants.sort(variantOrder);
    projected.set(identity, navigatorItem(identity, visibleVariants[0], matches));
  }

  return sorted([...projected.values()]);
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

function editionGroups(items: NavigatorItem[]): NavigatorGroup[] {
  const definitions = [
    ...SPECIES_GROUPS,
    { key: "other", heading: "Other" },
  ] as const;

  return definitions
    .map(({ key, heading }) => ({
      key,
      label: heading,
      items: sorted(
        items.filter(
          (item) =>
            editionGroupKey(item.current as Species | Rule) === key,
        ),
      ),
    }))
    .filter((group) => group.items.length > 0);
}

function structuredGroups(
  items: NavigatorItem[],
  field: "damage_type" | "type",
): NavigatorGroup[] {
  const buckets = new Map<string, NavigatorItem[]>();
  for (const item of items) {
    const rawValue = (item.current as Weapon | Creature)[field];
    const key =
      typeof rawValue === "string" ? rawValue.trim().toLowerCase() : "";
    const bucketKey = key || "other";
    const bucket = buckets.get(bucketKey);
    if (bucket) bucket.push(item);
    else buckets.set(bucketKey, [item]);
  }

  return [...buckets]
    .map(([key, entries]) => ({
      key,
      label: key === "other" ? "Other" : `${key[0].toUpperCase()}${key.slice(1)}`,
      items: sorted(entries),
    }))
    .sort((left, right) => {
      if (left.key === "other") return 1;
      if (right.key === "other") return -1;
      return left.label!.localeCompare(right.label!);
    });
}

function classGroups(
  visible: NavigatorItem[],
  all: ClassCatalogEntry[],
): NavigatorGroup[] {
  const bySourceKey = new Map(all.map((entry) => [entry.source_key, entry]));
  const buckets = new Map<
    string,
    { label: string; rootId: string | null; items: NavigatorItem[] }
  >();

  for (const item of visible) {
    const entry = item.current as ClassCatalogEntry;
    const parent = entry.subclass_of
      ? bySourceKey.get(entry.subclass_of.key)
      : undefined;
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
    if (bucket) bucket.items.push(item);
    else buckets.set(key, { label, rootId, items: [item] });
  }

  return [...buckets]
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

function ruleGroups(items: NavigatorItem[]): NavigatorGroup[] {
  const buckets = new Map<
    string,
    { label: string; items: NavigatorItem[] }
  >();
  for (const item of items) {
    const definition = RULE_TOPIC_GROUPS.get(ruleTopic(item.current) ?? "") ?? {
      key: "other-rules",
      label: "Other rules",
    };
    const bucket = buckets.get(definition.key);
    if (bucket) bucket.items.push(item);
    else buckets.set(definition.key, { label: definition.label, items: [item] });
  }

  return [...buckets]
    .map(([key, group]) => ({
      key,
      label: group.label,
      items: sorted(group.items),
    }))
    .sort((left, right) => {
      if (left.key === "other-rules") return 1;
      if (right.key === "other-rules") return -1;
      return left.label!.localeCompare(right.label!);
    });
}

export function buildNavigatorGroups(
  domain: CompendiumDomain,
  visible: CompendiumEntry[],
  all: CompendiumEntry[] = visible,
): NavigatorGroup[] {
  if (visible.length === 0) return [];
  const items = logicalItems(domain, visible, all);

  switch (domain) {
    case "species": {
      const grouped = editionGroups(items);
      return grouped.map((group) => ({
        ...group,
        items: group.items.filter(
          (item) =>
            group.key === "other"
              ? getSpeciesGroupKey(item.current as Species) === null
              : getSpeciesGroupKey(item.current as Species) === group.key,
        ),
      }));
    }
    case "classes":
      return classGroups(items, all as ClassCatalogEntry[]);
    case "weapons":
      return structuredGroups(items, "damage_type");
    case "creatures":
      return structuredGroups(items, "type");
    case "rules":
      return ruleGroups(items);
    case "backgrounds":
    case "armor":
    case "conditions":
    case "feats":
    case "magicitems":
    case "sections":
    case "spells":
      return [{ key: domain, label: null, items }];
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
