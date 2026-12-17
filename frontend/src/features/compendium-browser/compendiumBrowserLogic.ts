import type { Species } from "../../types";
import type {
  SpeciesEditionFilter,
  SpeciesGroup,
  SpeciesGroupKey,
  CompendiumEntry,
} from "./types";

export const SPECIES_EDITION_FILTERS: {
  key: SpeciesEditionFilter;
  label: string;
}[] = [
  { key: "all", label: "All" },
  { key: "5.5e", label: "5.5e" },
  { key: "5e", label: "5e" },
  { key: "third-party", label: "Third-party" },
];

export const SPECIES_GROUPS: { key: SpeciesGroupKey; heading: string }[] = [
  { key: "5.5e", heading: "5.5e" },
  { key: "5e", heading: "5e" },
  { key: "third-party", heading: "Third-party" },
];

export function filterReferenceEntries<T extends CompendiumEntry>(
  entries: T[],
  query: string,
): T[] {
  const trimmed = query.trim().toLowerCase();
  if (!trimmed) return entries;
  return entries.filter((entry) =>
    `${entry.name} ${entry.id}`.toLowerCase().includes(trimmed),
  );
}

export function getSpeciesGroupKey(species: Species): SpeciesGroupKey | null {
  return species.third_party ? "third-party" : species.edition;
}

export function matchesSpeciesEditionFilter(
  species: Species,
  filter: SpeciesEditionFilter,
): boolean {
  return filter === "all" || getSpeciesGroupKey(species) === filter;
}

export function filterSpeciesList(
  species: Species[],
  query: string,
  filter: SpeciesEditionFilter,
): Species[] {
  const needle = query.trim().toLowerCase();
  return species.filter(
    (s) =>
      matchesSpeciesEditionFilter(s, filter) &&
      s.name.toLowerCase().includes(needle),
  );
}

export function groupVisibleSpecies(visible: Species[]): SpeciesGroup[] {
  return SPECIES_GROUPS.map((g) => ({
    ...g,
    items: visible.filter((s) => getSpeciesGroupKey(s) === g.key),
  })).filter((g) => g.items.length > 0);
}
