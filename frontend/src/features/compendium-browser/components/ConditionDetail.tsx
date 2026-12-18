import type { Condition } from "../../../types";
import type { ReferenceEntryCardProps } from "../types";
import { CompendiumRichText } from "./CompendiumRichText";

interface ConditionDetailProps {
  entry: Condition;
  classes?: ReferenceEntryCardProps["classes"];
}

export function ConditionDetail({
  entry,
  classes = {},
}: ConditionDetailProps) {
  return typeof entry.description === "string" && entry.description.trim() ? (
    <section className={classes.calloutBlock} aria-label="Description">
      <h4 className={classes.sectionHeading}>Description</h4>
      <CompendiumRichText
        text={entry.description}
        className={classes.entryCardProse}
      />
    </section>
  ) : null;
}
