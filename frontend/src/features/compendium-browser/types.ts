import type {
  Armor,
  Background,
  ClassCatalogEntry,
  Condition,
  Creature,
  Feat,
  MagicItem,
  Rule,
  Section,
  Species,
  Spell,
  Weapon,
} from "../../types";
import type { Ref } from "react";

export type CompendiumDomain =
  | "species"
  | "classes"
  | "weapons"
  | "rules"
  | "creatures"
  | "backgrounds"
  | "armor"
  | "conditions"
  | "feats"
  | "magicitems"
  | "sections"
  | "spells";

export type CompendiumEntry =
  | Species
  | ClassCatalogEntry
  | Weapon
  | Rule
  | Creature
  | Background
  | Armor
  | Condition
  | Feat
  | MagicItem
  | Section
  | Spell;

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
  headingRef?: Ref<HTMLHeadingElement>;
  classes?: Partial<CompendiumModuleClasses>;
}

export interface CompendiumModuleClasses {
  compendium: string;
  compendiumHeader: string;
  compendiumDomains: string;
  compendiumDomain: string;
  compendiumLoadingState: string;
  compendiumErrorState: string;
  compendiumSearch: string;
  compendiumStatus: string;
  compendiumLayout: string;
  compendiumNavigator: string;
  compendiumGroup: string;
  compendiumGroupToggle: string;
  compendiumEntryList: string;
  compendiumEntry: string;
  compendiumEntrySource: string;
  compendiumEntrySummary: string;
  compendiumDetail: string;
  compendiumDetailPlaceholder: string;
  compendiumDetailBack: string;
  compendiumDetailTabs: string;
  compendiumDetailTab: string;
  narrativePane: string;
  narrativeTopBar: string;
  narrativeBadge: string;
  narrativeCopyBtn: string;
  narrativeReadAloud: string;
  narrativeReadAloudText: string;
  narrativeSections: string;
  narrativeState: string;
  narrativeHeading: string;
  narrativeProse: string;
  narrativeMeta: string;
  narrativeEvidence: string;
  narrativePrompt: string;
  narrativePromptMessages: string;
  narrativePromptMessage: string;
  entryCard: string;
  entryCardHeader: string;
  entryCardTitleGroup: string;
  entryCardDomain: string;
  entryCardTitle: string;
  entryCardBadges: string;
  publisherBadge: string;
  editionBadge: string;
  entryCardBody: string;
  entryCardProse: string;
  entryCardMeta: string;
  entryCardMetaItem: string;
  statGrid: string;
  statTile: string;
  statLabel: string;
  statValue: string;
  calloutBlock: string;
  sectionHeading: string;
  traitList: string;
  traitItem: string;
  traitName: string;
  traitDetail: string;
  pillRow: string;
  detailPill: string;
  factList: string;
  factItem: string;
  factTag: string;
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
