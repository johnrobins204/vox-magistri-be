import type { Armor } from "../../../types";
import type { ReferenceEntryCardProps } from "../types";

interface ArmorDetailProps {
  entry: Armor;
  classes?: ReferenceEntryCardProps["classes"];
}

export function ArmorDetail({ entry, classes = {} }: ArmorDetailProps) {
  const facts: [string, string][] = [];
  if (typeof entry.category === "string" && entry.category.trim()) {
    facts.push(["Category", entry.category.trim()]);
  }
  if (typeof entry.ac_base === "number") {
    facts.push(["Base AC", String(entry.ac_base)]);
  }
  if (typeof entry.ac_add_dexmod === "boolean") {
    facts.push([
      "Add Dexterity modifier",
      entry.ac_add_dexmod ? "Yes" : "No",
    ]);
  }
  if (typeof entry.ac_cap_dexmod === "number") {
    facts.push(["Dexterity modifier cap", String(entry.ac_cap_dexmod)]);
  }
  if (typeof entry.grants_stealth_disadvantage === "boolean") {
    facts.push([
      "Stealth disadvantage",
      entry.grants_stealth_disadvantage ? "Yes" : "No",
    ]);
  }
  if (typeof entry.strength_score_required === "number") {
    facts.push([
      "Strength requirement",
      String(entry.strength_score_required),
    ]);
  }

  return (
    <dl className={classes.traitList} role="group" aria-label="Armor facts">
      {facts.map(([label, value]) => (
        <div className={classes.traitItem} key={label}>
          <dt className={classes.traitName}>{label}</dt>
          <dd className={classes.traitDetail}>{value}</dd>
        </div>
      ))}
    </dl>
  );
}
