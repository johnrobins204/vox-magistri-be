import type { ReactNode } from "react";
import type {
  Background,
  Armor,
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
} from "../../../types";
import type { ReferenceEntryCardProps } from "../types";
import { BackgroundDetail } from "./BackgroundDetail";
import { ArmorDetail } from "./ArmorDetail";
import { ClassDetail } from "./ClassDetail";
import { ConditionDetail } from "./ConditionDetail";
import { CreatureDetail } from "./CreatureDetail";
import { FeatDetail } from "./FeatDetail";
import { MagicItemDetail } from "./MagicItemDetail";
import { RuleDetail } from "./RuleDetail";
import { SectionDetail } from "./SectionDetail";
import { SpellDetail } from "./SpellDetail";
import { SpeciesDetail } from "./SpeciesDetail";
import { WeaponDetail } from "./WeaponDetail";

const DOMAIN_LABELS: Record<ReferenceEntryCardProps["catalog"], string> = {
  species: "Species",
  classes: "Class",
  weapons: "Weapon",
  rules: "Rule",
  creatures: "Creature",
  backgrounds: "Background",
  armor: "Armor",
  conditions: "Condition",
  feats: "Feat",
  magicitems: "Magic Item",
  sections: "Section",
  spells: "Spell",
};

function getEntryEyebrow(
  catalog: ReferenceEntryCardProps["catalog"],
  entry: ReferenceEntryCardProps["entry"],
): string {
  if (catalog === "species") {
    const species = entry as Species;
    if (species.residual?.is_subspecies) {
      return species.residual.subspecies_of
        ? `${DOMAIN_LABELS.species} · Subspecies of ${species.residual.subspecies_of}`
        : `${DOMAIN_LABELS.species} · Subspecies`;
    }
    return DOMAIN_LABELS.species;
  }

  if (catalog === "classes") {
    const classEntry = entry as ClassCatalogEntry;
    return classEntry.subclass_of
      ? `${DOMAIN_LABELS.classes} · Subclass of ${classEntry.subclass_of.name}`
      : DOMAIN_LABELS.classes;
  }

  if (catalog === "creatures") {
    const creature = entry as Creature;
    const subtype = [creature.size, creature.type].filter(Boolean).join(" ");
    return subtype
      ? `${DOMAIN_LABELS.creatures} · ${subtype}`
      : DOMAIN_LABELS.creatures;
  }

  return DOMAIN_LABELS[catalog];
}

const DETAIL_RENDERERS: Record<
  ReferenceEntryCardProps["catalog"],
  (
    entry: ReferenceEntryCardProps["entry"],
    classes: NonNullable<ReferenceEntryCardProps["classes"]>,
  ) => ReactNode
> = {
  species: (entry, classes) => <SpeciesDetail entry={entry as Species} classes={classes} />,
  classes: (entry, classes) => <ClassDetail entry={entry as ClassCatalogEntry} classes={classes} />,
  weapons: (entry, classes) => <WeaponDetail entry={entry as Weapon} classes={classes} />,
  rules: (entry, classes) => <RuleDetail entry={entry as Rule} classes={classes} />,
  creatures: (entry, classes) => <CreatureDetail entry={entry as Creature} classes={classes} />,
  backgrounds: (entry, classes) => <BackgroundDetail entry={entry as Background} classes={classes} />,
  armor: (entry, classes) => <ArmorDetail entry={entry as Armor} classes={classes} />,
  conditions: (entry, classes) => <ConditionDetail entry={entry as Condition} classes={classes} />,
  feats: (entry, classes) => <FeatDetail entry={entry as Feat} classes={classes} />,
  magicitems: (entry, classes) => <MagicItemDetail entry={entry as MagicItem} classes={classes} />,
  sections: (entry, classes) => <SectionDetail entry={entry as Section} classes={classes} />,
  spells: (entry, classes) => <SpellDetail entry={entry as Spell} classes={classes} />,
};

export function ReferenceEntryCard({
  catalog,
  entry,
  headingRef,
  classes = {},
}: ReferenceEntryCardProps) {
  const publisher =
    "publisher" in entry && entry.publisher ? entry.publisher : null;
  const edition = entry.edition ?? null;
  const eyebrow = getEntryEyebrow(catalog, entry);

  return (
    <article className={classes.entryCard} data-edition={edition ?? "none"}>
      <header className={classes.entryCardHeader}>
        <div className={classes.entryCardTitleGroup}>
          <span className={classes.entryCardDomain}>{eyebrow}</span>
          <h3 ref={headingRef} tabIndex={-1} className={classes.entryCardTitle}>
            {entry.name}
          </h3>
        </div>
        {publisher || edition ? (
          <div className={classes.entryCardBadges}>
            {publisher ? (
              <span className={classes.publisherBadge} aria-label={`Publisher ${publisher}`}>
                {publisher}
              </span>
            ) : null}
            {edition ? (
              <span className={classes.editionBadge} data-edition={edition} aria-label={`Edition ${edition}`}>
                {edition}
              </span>
            ) : null}
          </div>
        ) : null}
      </header>

      <div className={classes.entryCardBody}>
        {DETAIL_RENDERERS[catalog]?.(entry, classes)}
      </div>
    </article>
  );
}
