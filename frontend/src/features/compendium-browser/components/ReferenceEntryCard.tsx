import type { Creature, Rule } from "../../../types";
import type { ReferenceEntryCardProps } from "../types";

export function ReferenceEntryCard({
  catalog,
  entry,
}: ReferenceEntryCardProps) {
  return (
    <article>
      <h3>{entry.name}</h3>
      {catalog === "rules" ? (
        <p>{(entry as Rule).description}</p>
      ) : (
        <p>
          CR {(entry as Creature).cr}
          {(entry as Creature).armor_class != null
            ? ` · AC ${(entry as Creature).armor_class}`
            : ""}
          {(entry as Creature).hit_points != null
            ? ` · HP ${(entry as Creature).hit_points}`
            : ""}
        </p>
      )}
    </article>
  );
}
