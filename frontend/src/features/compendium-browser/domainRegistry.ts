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
] satisfies CompendiumDomainDefinition[];

export const COMPENDIUM_DOMAIN_REGISTRY: Record<
  CompendiumDomain,
  CompendiumDomainDefinition
> = Object.fromEntries(
  COMPENDIUM_DOMAINS.map((domain) => [domain.key, domain]),
) as Record<CompendiumDomain, CompendiumDomainDefinition>;
