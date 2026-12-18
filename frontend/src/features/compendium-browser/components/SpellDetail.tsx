import type { Spell } from "../../../types";
import type { ReferenceEntryCardProps } from "../types";
import { CompendiumRichText } from "./CompendiumRichText";

interface SpellDetailProps {
  entry: Spell;
  classes?: ReferenceEntryCardProps["classes"];
}

export function SpellDetail({ entry, classes = {} }: SpellDetailProps) {
  const range =
    entry.range_text?.trim() ||
    (entry.range != null
      ? [String(entry.range), entry.range_unit?.trim()]
          .filter(Boolean)
          .join(" ")
      : "");
  const damageTypes = (entry.damage_types ?? [])
    .map((damageType) => damageType.trim())
    .filter(Boolean)
    .join(", ");
  const facts = [
    ["Level", String(entry.level)],
    ["School", entry.school?.trim() || null],
    ["Classes", entry.classes?.map((spellClass) => spellClass.trim()).filter(Boolean).join(", ") || null],
    ["Casting time", entry.casting_time?.trim() || null],
    ["Range", range || null],
    ["Duration", entry.duration?.trim() || null],
    ["Concentration", entry.concentration ? "Yes" : "No"],
    ["Ritual", entry.ritual ? "Yes" : "No"],
    ["Verbal components", entry.verbal ? "Yes" : "No"],
    ["Somatic components", entry.somatic ? "Yes" : "No"],
    ["Material components", entry.material ? "Yes" : "No"],
    ["Material", entry.material_specified?.trim() || null],
    ["Saving throw", entry.saving_throw_ability?.trim() || null],
    ["Attack roll", entry.attack_roll ? "Yes" : "No"],
    ["Damage", entry.damage_roll?.trim() || null],
    ["Damage types", damageTypes || null],
  ].filter((fact): fact is [string, string] => Boolean(fact[1]));

  return (
    <>
      <dl
        className={classes.traitList}
        role="group"
        aria-label="Spell facts"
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

      {entry.higher_level?.trim() ? (
        <section className={classes.calloutBlock} aria-label="At higher levels">
          <h4 className={classes.sectionHeading}>At higher levels</h4>
          <CompendiumRichText
            text={entry.higher_level}
            className={classes.entryCardProse}
          />
        </section>
      ) : null}
    </>
  );
}
