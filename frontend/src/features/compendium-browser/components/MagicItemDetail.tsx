import type { MagicItem } from "../../../types";
import type { ReferenceEntryCardProps } from "../types";
import { CompendiumRichText } from "./CompendiumRichText";

interface MagicItemDetailProps {
  entry: MagicItem;
  classes?: ReferenceEntryCardProps["classes"];
}

export function MagicItemDetail({
  entry,
  classes = {},
}: MagicItemDetailProps) {
  const facts = [
    ["Type", entry.type?.trim() || null],
    ["Rarity", entry.rarity?.trim() || null],
    ["Requires attunement", entry.requires_attunement ? "Yes" : "No"],
    ["Attunement detail", entry.attunement_detail?.trim() || null],
  ].filter((fact): fact is [string, string] => Boolean(fact[1]));

  return (
    <>
      <dl
        className={classes.traitList}
        role="group"
        aria-label="Magic item facts"
      >
        {facts.map(([label, value]) => (
          <div className={classes.traitItem} key={label}>
            <dt className={classes.traitName}>{label}</dt>
            <dd className={classes.traitDetail}>{value}</dd>
          </div>
        ))}
      </dl>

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
