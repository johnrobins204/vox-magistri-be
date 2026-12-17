import type {
  Background,
  ClassCatalogEntry,
  Creature,
  Rule,
  Species,
  Weapon,
} from "../../../types";
import type { ReferenceEntryCardProps } from "../types";

export function ReferenceEntryCard({
  catalog,
  entry,
}: ReferenceEntryCardProps) {
  const source = "source" in entry ? entry.source : null;
  const edition = "edition" in entry ? entry.edition : null;
  const publisher = "publisher" in entry ? entry.publisher : null;

  return (
    <article>
      <h3>{entry.name}</h3>
      <p>
        <strong>ID:</strong> {entry.id}
        {edition ? ` · Edition: ${edition}` : ""}
        {source ? ` · Source: ${source}` : ""}
        {publisher ? ` · ${publisher}` : ""}
      </p>
      {catalog === "species" ? <SpeciesFacts entry={entry as Species} /> : null}
      {catalog === "classes" ? (
        <ClassFacts entry={entry as ClassCatalogEntry} />
      ) : null}
      {catalog === "weapons" ? <WeaponFacts entry={entry as Weapon} /> : null}
      {catalog === "rules" ? <p>{(entry as Rule).description}</p> : null}
      {catalog === "creatures" ? (
        <CreatureFacts entry={entry as Creature} />
      ) : null}
      {catalog === "backgrounds" ? (
        <BackgroundFacts entry={entry as Background} />
      ) : null}
    </article>
  );
}

function SpeciesFacts({ entry }: { entry: Species }) {
  return (
    <>
      <p>Creature type: {entry.creature_type}</p>
      <p>{entry.description}</p>
      <p>{entry.character_creation_implications}</p>
    </>
  );
}

function ClassFacts({ entry }: { entry: ClassCatalogEntry }) {
  return (
    <ul>
      {entry.facts.map((fact, index) => (
        <li key={`${fact.kind}-${fact.value}-${index}`}>
          {fact.kind === "hit_die"
            ? `Hit die: ${fact.value}`
            : `Level ${fact.level}: ${fact.value}`}
        </li>
      ))}
    </ul>
  );
}

function WeaponFacts({ entry }: { entry: Weapon }) {
  return (
    <p>
      {[entry.damage_dice, entry.damage_type, ...entry.properties]
        .filter(Boolean)
        .join(" · ")}
    </p>
  );
}

function CreatureFacts({ entry }: { entry: Creature }) {
  return (
    <>
      <p>
        CR {entry.cr}
        {entry.armor_class != null ? ` · AC ${entry.armor_class}` : ""}
        {entry.hit_points != null ? ` · HP ${entry.hit_points}` : ""}
      </p>
      <p>
        {entry.size} {entry.type} · {entry.alignment}
      </p>
    </>
  );
}

function BackgroundFacts({ entry }: { entry: Background }) {
  return (
    <>
      <p>{entry.description}</p>
      {entry.benefits?.length ? (
        <ul>
          {entry.benefits.map((benefit) => (
            <li key={`${benefit.type}-${benefit.name}`}>
              <strong>{benefit.name}</strong> ({benefit.type}):{" "}
              {benefit.description}
            </li>
          ))}
        </ul>
      ) : null}
    </>
  );
}
