import * as referenceApi from "../../shared/lib/api";
import type {
  CompendiumDomain,
  CompendiumDomainDefinition,
} from "./types";

export const COMPENDIUM_DOMAINS = [
  { key: "species", label: "Species", load: () => referenceApi.getSpecies() },
  { key: "classes", label: "Classes", load: () => referenceApi.getClasses() },
  { key: "weapons", label: "Weapons", load: () => referenceApi.getWeapons() },
  { key: "rules", label: "Rules", load: () => referenceApi.getRules() },
  { key: "creatures", label: "Creatures", load: () => referenceApi.getCreatures() },
  {
    key: "backgrounds",
    label: "Backgrounds",
    load: () => referenceApi.getBackgrounds(),
  },
  { key: "armor", label: "Armor", load: () => referenceApi.getArmor() },
  {
    key: "conditions",
    label: "Conditions",
    load: () => referenceApi.getConditions(),
  },
  { key: "feats", label: "Feats", load: () => referenceApi.getFeats() },
  {
    key: "magicitems",
    label: "Magic Items",
    load: () => referenceApi.getMagicItems(),
  },
  { key: "sections", label: "Sections", load: () => referenceApi.getSections() },
  { key: "spells", label: "Spells", load: () => referenceApi.getSpells() },
] satisfies CompendiumDomainDefinition[];

export const COMPENDIUM_DOMAIN_REGISTRY: Record<
  CompendiumDomain,
  CompendiumDomainDefinition
> = Object.fromEntries(
  COMPENDIUM_DOMAINS.map((domain) => [domain.key, domain]),
) as Record<CompendiumDomain, CompendiumDomainDefinition>;
