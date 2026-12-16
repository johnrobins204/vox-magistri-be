import type { Creature, Rule, Species } from "../../types";

export interface ReferenceBrowserProps {
  catalog: "rules" | "creatures";
  onClose: () => void;
}

export interface ReferenceEntryCardProps {
  catalog: "rules" | "creatures";
  entry: Rule | Creature;
}

export interface SpeciesBrowserProps {
  species: Species[];
  onPick: (species: Species) => void;
  onClose: () => void;
}

export type SpeciesGroupKey = "5.5e" | "5e" | "third-party";
export type SpeciesEditionFilter = "all" | SpeciesGroupKey;

export interface SpeciesGroup {
  key: SpeciesGroupKey;
  heading: string;
  items: Species[];
}

export interface SpeciesCardProps {
  species: Species;
  onPick: (species: Species) => void;
}
