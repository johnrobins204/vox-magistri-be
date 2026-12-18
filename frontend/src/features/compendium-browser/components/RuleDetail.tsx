import type { Rule } from "../../../types";
import type { ReferenceEntryCardProps } from "../types";
import { CompendiumRichText } from "./CompendiumRichText";

interface RuleDetailProps {
  entry: Rule;
  classes?: ReferenceEntryCardProps["classes"];
}

export function RuleDetail({ entry, classes = {} }: RuleDetailProps) {
  if (!entry.description?.trim()) return null;

  return (
    <section className={classes.calloutBlock} aria-label="Description">
      <h4 className={classes.sectionHeading}>Description</h4>
      <CompendiumRichText
        text={entry.description}
        className={classes.entryCardProse}
      />
    </section>
  );
}
