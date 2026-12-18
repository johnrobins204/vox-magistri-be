import type {
  Background,
  ClassCatalogEntry,
  Creature,
  Rule,
  Species,
  Weapon,
} from "../../../types";
import type { ReferenceEntryCardProps } from "../types";
import { BackgroundDetail } from "./BackgroundDetail";
import { ClassDetail } from "./ClassDetail";
import { CreatureDetail } from "./CreatureDetail";
import { RuleDetail } from "./RuleDetail";
import { SpeciesDetail } from "./SpeciesDetail";
import { WeaponDetail } from "./WeaponDetail";

const DOMAIN_LABELS: Record<ReferenceEntryCardProps["catalog"], string> = {
  species: "Species",
  classes: "Class",
  weapons: "Weapon",
  rules: "Rule",
  creatures: "Creature",
  backgrounds: "Background",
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
        {catalog === "species" ? (
          <SpeciesDetail entry={entry as Species} classes={classes} />
        ) : catalog === "classes" ? (
          <ClassDetail entry={entry as ClassCatalogEntry} classes={classes} />
        ) : catalog === "weapons" ? (
          <WeaponDetail entry={entry as Weapon} classes={classes} />
        ) : catalog === "rules" ? (
          <RuleDetail entry={entry as Rule} classes={classes} />
        ) : catalog === "creatures" ? (
          <CreatureDetail entry={entry as Creature} classes={classes} />
        ) : (
          <BackgroundDetail entry={entry as Background} classes={classes} />
        )}
      </div>
    </article>
  );
}
