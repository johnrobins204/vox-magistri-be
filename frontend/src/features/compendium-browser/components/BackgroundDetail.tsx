import type { Background, BackgroundBenefit } from "../../../types";
import type { ReferenceEntryCardProps } from "../types";
import { CompendiumRichText } from "./CompendiumRichText";

interface BackgroundDetailProps {
  entry: Background;
  classes?: ReferenceEntryCardProps["classes"];
}

const BENEFIT_ORDER = [
  "ability_score",
  "skill_proficiency",
  "tool_proficiency",
  "language",
  "equipment",
  "feat",
  "feature",
  "suggested_characteristics",
  "connection_and_memento",
  "adventures_and_advancement",
];

const BENEFIT_LABELS: Record<string, string> = {
  ability_score: "Ability scores",
  skill_proficiency: "Skills",
  tool_proficiency: "Tools",
  language: "Languages",
  equipment: "Equipment",
  feat: "Origin feat",
  feature: "Feature",
  suggested_characteristics: "Suggested characteristics",
  connection_and_memento: "Connections and mementos",
  adventures_and_advancement: "Adventures and advancement",
};

function benefitTypeKey(type: string): string {
  return type.trim().toLowerCase().replace(/[^a-z0-9]+/g, "_");
}

function benefitLabel(type: string): string {
  const key = benefitTypeKey(type);
  if (BENEFIT_LABELS[key]) return BENEFIT_LABELS[key];
  const words = key.split("_").filter(Boolean);
  if (words.length === 0) return "Benefit";
  return `${words[0].charAt(0).toUpperCase()}${words[0].slice(1)}${words
    .slice(1)
    .map((word) => ` ${word}`)
    .join("")}`;
}

function groupBenefits(benefits: BackgroundBenefit[]) {
  const groups = new Map<
    string,
    { label: string; sourceIndex: number; benefits: BackgroundBenefit[] }
  >();

  benefits.forEach((benefit, sourceIndex) => {
    const key = benefitTypeKey(benefit.type);
    const group = groups.get(key);
    if (group) group.benefits.push(benefit);
    else {
      groups.set(key, {
        label: benefitLabel(benefit.type),
        sourceIndex,
        benefits: [benefit],
      });
    }
  });

  return [...groups.entries()]
    .map(([key, group]) => ({
      key,
      ...group,
      priority: BENEFIT_ORDER.includes(key)
        ? BENEFIT_ORDER.indexOf(key)
        : BENEFIT_ORDER.length,
    }))
    .sort(
      (left, right) =>
        left.priority - right.priority ||
        left.sourceIndex - right.sourceIndex,
    );
}

export function BackgroundDetail({
  entry,
  classes = {},
}: BackgroundDetailProps) {
  const groups = groupBenefits(entry.benefits ?? []);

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

      {groups.length > 0 ? (
        <section
          className={classes.calloutBlock}
          aria-label="Background benefits"
        >
          <h4 className={classes.sectionHeading}>Background benefits</h4>
          {groups.map((group) => (
            <section
              className={classes.traitList}
              aria-label={group.label}
              role="group"
              key={group.key}
            >
              <h5 className={classes.sectionHeading}>{group.label}</h5>
              {group.benefits.map((benefit, index) => (
                <article
                  className={classes.traitItem}
                  key={`${benefit.name}-${index}`}
                >
                  <h6 className={classes.traitName}>{benefit.name}</h6>
                  <CompendiumRichText
                    text={benefit.description}
                    className={classes.traitDetail}
                  />
                </article>
              ))}
            </section>
          ))}
        </section>
      ) : null}
    </>
  );
}
