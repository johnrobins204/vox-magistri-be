import type { ClassCatalogEntry } from "../../../types";
import type { ReferenceEntryCardProps } from "../types";
import { CompendiumRichText } from "./CompendiumRichText";

interface ClassDetailProps {
  entry: ClassCatalogEntry;
  classes?: ReferenceEntryCardProps["classes"];
}

function displayClassValue(value: string | { name: string }): string {
  return typeof value === "string" ? value : value.name;
}

function displayCasterType(value: string): string {
  const normalized = value.replaceAll("_", " ").toLowerCase();
  return `${normalized.charAt(0).toUpperCase()}${normalized.slice(1)}`;
}

function isColumnPlaceholder(value: string): boolean {
  return value.trim().toLowerCase() === "[column data]";
}

export function ClassDetail({ entry, classes = {} }: ClassDetailProps) {
  const facts = [
    ["Hit die", entry.hit_dice?.trim()],
    [
      "Primary abilities",
      entry.primary_abilities.length
        ? entry.primary_abilities.map(displayClassValue).join(", ")
        : null,
    ],
    [
      "Saving throws",
      entry.saving_throws.length
        ? entry.saving_throws.map(displayClassValue).join(", ")
        : null,
    ],
    [
      "Spellcasting",
      entry.caster_type && entry.caster_type !== "NONE"
        ? displayCasterType(entry.caster_type)
        : null,
    ],
  ].filter((fact): fact is [string, string] => Boolean(fact[1]));
  const progressionFeatures = entry.features.filter(
    (feature) => (feature.data_for_class_table?.length ?? 0) > 0,
  );
  const progressionLevels = [
    ...new Set(
      progressionFeatures.flatMap((feature) =>
        (feature.data_for_class_table ?? []).map(({ level }) => level),
      ),
    ),
  ].sort((left, right) => left - right);
  const progressionValues = progressionFeatures.map((feature) => ({
    feature,
    byLevel: new Map(
      (feature.data_for_class_table ?? []).map(({ level, column_value }) => [
        level,
        column_value,
      ]),
    ),
  }));
  const features = entry.features
    .filter(
      (feature) =>
        !progressionFeatures.includes(feature) ||
        (!isColumnPlaceholder(feature.desc) && Boolean(feature.desc.trim())),
    )
    .map((feature, sourceIndex) => ({
      feature,
      sourceIndex,
      level: Math.min(...feature.gained_at.map(({ level }) => level)),
    }))
    .sort(
      (left, right) =>
        left.level - right.level ||
        left.feature.name.localeCompare(right.feature.name) ||
        left.sourceIndex - right.sourceIndex,
    );

  return (
    <>
      {entry.description?.trim() ? (
        <section className={classes.calloutBlock} aria-label="Description">
          <h4 className={classes.sectionHeading}>Description</h4>
          <CompendiumRichText
            text={entry.description}
            className={classes.entryCardProse}
          />
        </section>
      ) : null}

      {facts.length > 0 ? (
        <dl
          className={classes.traitList}
          role="group"
          aria-label="Class facts"
        >
          {facts.map(([label, value]) => (
            <div className={classes.traitItem} key={label}>
              <dt className={classes.traitName}>{label}</dt>
              <dd className={classes.traitDetail}>{value}</dd>
            </div>
          ))}
        </dl>
      ) : null}

      {progressionFeatures.length > 0 ? (
        <section
          className={classes.calloutBlock}
          aria-label="Class progression"
        >
          <h4 className={classes.sectionHeading}>Class progression</h4>
          <div className={classes.entryCardProse}>
            <table aria-label="Class progression">
              <thead>
                <tr>
                  <th scope="col">Level</th>
                  {progressionFeatures.map((feature) => (
                    <th scope="col" key={feature.key}>
                      {feature.name}
                    </th>
                  ))}
                </tr>
              </thead>
              <tbody>
                {progressionLevels.map((level) => (
                  <tr key={level}>
                    <th scope="row">{level}</th>
                    {progressionValues.map(({ feature, byLevel }) => (
                      <td key={feature.key}>{byLevel.get(level) ?? "—"}</td>
                    ))}
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </section>
      ) : null}

      {features.length > 0 ? (
        <section className={classes.calloutBlock} aria-label="Class features">
          <h4 className={classes.sectionHeading}>Class features</h4>
          <div className={classes.traitList}>
            {features.map(({ feature, level, sourceIndex }) => (
              <article
                className={classes.traitItem}
                key={`${feature.key}-${sourceIndex}`}
              >
                <h5 className={classes.traitName}>
                  {Number.isFinite(level) ? `Level ${level} · ` : ""}
                  {feature.name}
                </h5>
                <CompendiumRichText
                  text={feature.desc}
                  className={classes.traitDetail}
                />
              </article>
            ))}
          </div>
        </section>
      ) : null}
    </>
  );
}
