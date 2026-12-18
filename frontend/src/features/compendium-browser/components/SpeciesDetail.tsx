import type { Species } from "../../../types";
import type { ReferenceEntryCardProps } from "../types";
import { CompendiumRichText } from "./CompendiumRichText";

interface SpeciesDetailProps {
  entry: Species;
  classes?: ReferenceEntryCardProps["classes"];
}

export function SpeciesDetail({ entry, classes = {} }: SpeciesDetailProps) {
  const description = entry.description?.trim() || entry.residual?.desc?.trim();
  const facts = [
    ["Creature type", entry.creature_type?.trim()],
  ].filter((fact): fact is [string, string] => Boolean(fact[1]));
  const traits = (entry.residual?.traits ?? [])
    .map((trait, sourceIndex) => ({ trait, sourceIndex }))
    .sort((left, right) => {
      const leftOrder = left.trait.order ?? Number.POSITIVE_INFINITY;
      const rightOrder = right.trait.order ?? Number.POSITIVE_INFINITY;
      return (
        leftOrder - rightOrder ||
        left.sourceIndex - right.sourceIndex
      );
    });

  return (
    <>
      {description ? (
        <section className={classes.calloutBlock} aria-label="Description">
          <h4 className={classes.sectionHeading}>Description</h4>
          <CompendiumRichText
            text={description}
            className={classes.entryCardProse}
          />
        </section>
      ) : null}

      {facts.length > 0 ? (
        <dl
          className={classes.traitList}
          role="group"
          aria-label="Species facts"
        >
          {facts.map(([label, value]) => (
            <div className={classes.traitItem} key={label}>
              <dt className={classes.traitName}>{label}</dt>
              <dd className={classes.traitDetail}>{value}</dd>
            </div>
          ))}
        </dl>
      ) : null}

      {entry.character_creation_implications?.trim() ? (
        <section
          className={classes.calloutBlock}
          aria-label="Character creation"
        >
          <h4 className={classes.sectionHeading}>Character creation</h4>
          <CompendiumRichText
            text={entry.character_creation_implications}
            className={classes.entryCardProse}
          />
        </section>
      ) : null}

      {traits.length > 0 ? (
        <section className={classes.calloutBlock} aria-label="Traits">
          <h4 className={classes.sectionHeading}>Traits</h4>
          <ol className={classes.traitList}>
            {traits.map(({ trait, sourceIndex }) => (
              <li
                className={classes.traitItem}
                key={`${trait.name}-${sourceIndex}`}
              >
                <strong className={classes.traitName}>{trait.name}</strong>
                <CompendiumRichText
                  text={trait.desc}
                  className={classes.traitDetail}
                />
              </li>
            ))}
          </ol>
        </section>
      ) : null}
    </>
  );
}
