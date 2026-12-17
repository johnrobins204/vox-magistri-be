import type {
  Background,
  ClassCatalogEntry,
  Creature,
  Rule,
  Species,
  Weapon,
} from "../../types";

export type CompendiumDomain =
  | "species"
  | "classes"
  | "weapons"
  | "rules"
  | "creatures"
  | "backgrounds";

export type CompendiumEntry =
  | Species
  | ClassCatalogEntry
  | Weapon
  | Rule
  | Creature
  | Background;

export interface CompendiumDomainDefinition {
  key: CompendiumDomain;
  label: string;
  load: () => Promise<CompendiumEntry[]>;
}

export interface CompendiumProps {
  initialDomain?: CompendiumDomain;
  onClose?: () => void;
}

export interface ReferenceBrowserProps {
  catalog: "rules" | "creatures";
  onClose: () => void;
}

export interface ReferenceEntryCardProps {
  catalog: CompendiumDomain;
  entry: CompendiumEntry;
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
