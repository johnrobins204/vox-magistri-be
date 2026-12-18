import type { Section } from "../../../types";
import type { ReferenceEntryCardProps } from "../types";
import { CompendiumRichText } from "./CompendiumRichText";

interface SectionDetailProps {
  entry: Section;
  classes?: ReferenceEntryCardProps["classes"];
}

export function SectionDetail({ entry, classes = {} }: SectionDetailProps) {
  const parent = entry.parent?.trim();

  return (
    <>
      {parent ? (
        <dl
          className={classes.traitList}
          role="group"
          aria-label="Section facts"
        >
          <div className={classes.traitItem}>
            <dt className={classes.traitName}>Parent</dt>
            <dd className={classes.traitDetail}>{parent}</dd>
          </div>
        </dl>
      ) : null}

      {entry.description?.trim() ? (
        <section className={classes.calloutBlock} aria-label="Description">
          <h4 className={classes.sectionHeading}>Description</h4>
          <CompendiumRichText
            text={entry.description}
            className={classes.entryCardProse}
          />
        </section>
      ) : null}
    </>
  );
}
