import type { Feat } from "../../../types";
import type { ReferenceEntryCardProps } from "../types";
import { CompendiumRichText } from "./CompendiumRichText";

interface FeatDetailProps {
  entry: Feat;
  classes?: ReferenceEntryCardProps["classes"];
}

export function FeatDetail({ entry, classes = {} }: FeatDetailProps) {
  const facts = [
    ["Type", entry.type?.trim() || null],
    ["Prerequisite", entry.prerequisite?.trim() || null],
  ].filter((fact): fact is [string, string] => Boolean(fact[1]));
  const benefits = (entry.benefits ?? []).filter(
    (benefit) =>
      Boolean(benefit.name?.trim()) ||
      Boolean(benefit.type?.trim()) ||
      Boolean(benefit.desc?.trim()),
  );
  const description =
    typeof entry.description === "string" ? entry.description.trim() : "";

  return (
    <>
      {facts.length > 0 ? (
        <dl className={classes.traitList} role="group" aria-label="Feat facts">
          {facts.map(([label, value]) => (
            <div className={classes.traitItem} key={label}>
              <dt className={classes.traitName}>{label}</dt>
              <dd className={classes.traitDetail}>{value}</dd>
            </div>
          ))}
        </dl>
      ) : null}

      {description ? (
        <section className={classes.calloutBlock} aria-label="Description">
          <h4 className={classes.sectionHeading}>Description</h4>
          <CompendiumRichText
            text={entry.description}
            className={classes.entryCardProse}
          />
        </section>
      ) : null}

      {benefits.length > 0 ? (
        <section className={classes.calloutBlock} aria-label="Feat benefits">
          <h4 className={classes.sectionHeading}>Feat benefits</h4>
          <div className={classes.traitList}>
            {benefits.map((benefit, index) => (
              <article
                className={classes.traitItem}
                key={`${benefit.name ?? benefit.type ?? "benefit"}-${index}`}
              >
                {benefit.name?.trim() ? (
                  <h5 className={classes.traitName}>{benefit.name}</h5>
                ) : null}
                {benefit.type?.trim() ? (
                  <p className={classes.traitDetail}>
                    <strong>Type:</strong> {benefit.type}
                  </p>
                ) : null}
                {benefit.desc?.trim() ? (
                  <CompendiumRichText
                    text={benefit.desc}
                    className={classes.traitDetail}
                  />
                ) : null}
              </article>
            ))}
          </div>
        </section>
      ) : null}
    </>
  );
}
