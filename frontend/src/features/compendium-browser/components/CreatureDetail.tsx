import type {
  AbilityScores,
  Creature,
  CreatureActionAttack,
  CreatureDamageType,
  StatEntry,
} from "../../../types";
import type { ReferenceEntryCardProps } from "../types";
import { CompendiumRichText } from "./CompendiumRichText";

interface CreatureDetailProps {
  entry: Creature;
  classes?: ReferenceEntryCardProps["classes"];
}

type CreatureActionSection = {
  label: string;
  entries: StatEntry[];
};

const ABILITIES: Array<{ key: keyof AbilityScores; label: string }> = [
  { key: "strength", label: "STR" },
  { key: "dexterity", label: "DEX" },
  { key: "constitution", label: "CON" },
  { key: "intelligence", label: "INT" },
  { key: "wisdom", label: "WIS" },
  { key: "charisma", label: "CHA" },
];

const SPEED_ORDER = ["walk", "climb", "fly", "swim", "burrow"];
const SENSE_KEYS = [
  ["normal_sight_range", "Normal"],
  ["blindsight_range", "Blindsight"],
  ["darkvision_range", "Darkvision"],
  ["tremorsense_range", "Tremorsense"],
  ["truesight_range", "Truesight"],
] as const;

function signed(value: number): string {
  return value >= 0 ? `+${value}` : String(value);
}

function words(value: string): string {
  return value
    .replaceAll("_", " ")
    .toLowerCase()
    .replace(/\b\w/g, (character) => character.toUpperCase());
}

function modifierFor(score: number): number {
  return Math.floor((score - 10) / 2);
}

function displayNumber(value: number): string {
  return new Intl.NumberFormat("en-US").format(value);
}

function displayNamedDamage(value: CreatureDamageType | null | undefined): string {
  if (!value) return "";
  return typeof value === "string" ? words(value) : value.name;
}

function displayDamage(
  count: number | null | undefined,
  die: string | null | undefined,
  bonus: number | null | undefined,
  type: CreatureDamageType | null | undefined,
): string {
  const dice = count != null && die ? `${count}${die.toLowerCase()}` : "";
  const bonusText =
    bonus == null || bonus === 0
      ? ""
      : `${bonus > 0 ? " + " : " - "}${Math.abs(bonus)}`;
  return [dice ? `${dice}${bonusText}` : bonus == null ? "" : String(bonus), displayNamedDamage(type)]
    .filter(Boolean)
    .join(" ");
}

function titleMap(
  values: Record<string, number>,
  abbreviateAbilities = false,
): Array<[string, string]> {
  const abbreviations = new Map<keyof AbilityScores, string>(
    ABILITIES.map(({ key, label }) => [
      key,
      label.charAt(0) + label.slice(1).toLowerCase(),
    ]),
  );
  return Object.entries(values).map(([key, value]) => [
    abbreviateAbilities && abbreviations.has(key as keyof AbilityScores)
      ? abbreviations.get(key as keyof AbilityScores)!
      : words(key),
    signed(value),
  ]);
}

function orderedNumbers(
  values: Record<string, number>,
  preferred: string[],
  unit: string,
): string {
  const seen = new Set<string>();
  const entries = [
    ...preferred
      .filter((key) => {
        seen.add(key);
        return values[key] != null;
      })
      .map((key) => [key, values[key]] as const),
    ...Object.entries(values)
      .filter(([key]) => !seen.has(key))
      .sort(([left], [right]) => left.localeCompare(right)),
  ];
  return entries
    .map(([key, value]) => `${words(key)} ${displayNumber(value)} ${unit}`)
    .join(", ");
}

function FactList({
  label,
  facts,
  classes,
}: {
  label: string;
  facts: Array<[string, string | null]>;
  classes: ReferenceEntryCardProps["classes"];
}) {
  const visible = facts.filter(
    (fact): fact is [string, string] => Boolean(fact[1]),
  );
  if (visible.length === 0) return null;

  return (
    <dl className={classes.factList} role="group" aria-label={label}>
      {visible.map(([factLabel, value]) => (
        <div className={classes.factItem} key={factLabel}>
          <dt className={classes.statLabel}>{factLabel}</dt>
          <dd className={classes.traitDetail}>{value}</dd>
        </div>
      ))}
    </dl>
  );
}

function AttackDetail({
  attack,
  classes,
}: {
  attack: CreatureActionAttack;
  classes: ReferenceEntryCardProps["classes"];
}) {
  const name = attack.name?.trim() || "Attack";
  const distance = attack.distance_unit?.trim() || "ft.";
  const distanceRange = [
    attack.range != null ? displayNumber(attack.range) : null,
    attack.long_range != null ? displayNumber(attack.long_range) : null,
  ]
    .filter(Boolean)
    .join("/");
  const facts = [
    ["Type", attack.attack_type ? words(attack.attack_type) : null],
    ["To hit", attack.to_hit_mod != null ? signed(attack.to_hit_mod) : null],
    [
      "Reach",
      attack.reach != null
        ? `${displayNumber(attack.reach)} ${distance}`
        : null,
    ],
    ["Range", distanceRange ? `${distanceRange} ${distance}` : null],
    [
      "Damage",
      displayDamage(
        attack.damage_die_count,
        attack.damage_die_type,
        attack.damage_bonus,
        attack.damage_type,
      ) || null,
    ],
    [
      "Extra damage",
      displayDamage(
        attack.extra_damage_die_count,
        attack.extra_damage_die_type,
        attack.extra_damage_bonus,
        attack.extra_damage_type,
      ) || null,
    ],
    [
      "Target limitation",
      attack.target_creature_only === true ? "Creatures only" : null,
    ],
  ] as Array<[string, string | null]>;

  return (
    <section
      className={classes.calloutBlock}
      aria-label={name}
    >
      <h6 className={classes.traitName}>{name}</h6>
      <FactList label={`${name} facts`} facts={facts} classes={classes} />
    </section>
  );
}

function ActionSection({
  section,
  residualActions,
  classes,
}: {
  section: CreatureActionSection;
  residualActions: NonNullable<Creature["residual"]>["actions"];
  classes: ReferenceEntryCardProps["classes"];
}) {
  if (section.entries.length === 0) return null;

  return (
    <section className={classes.calloutBlock} aria-label={section.label}>
      <h4 className={classes.sectionHeading}>{section.label}</h4>
      <div className={classes.traitList}>
        {section.entries.map((action, index) => {
          const attacks = (residualActions ?? [])
            .filter(
              (residualAction) =>
                residualAction.name?.toLowerCase() === action.name.toLowerCase(),
            )
            .flatMap((residualAction) => residualAction.attacks ?? []);

          return (
            <article
              className={classes.traitItem}
              key={`${action.name}-${index}`}
            >
              <h5 className={classes.traitName}>{action.name}</h5>
              {action.usage ? (
                <span className={classes.detailPill}>{action.usage}</span>
              ) : null}
              {action.cost != null ? (
                <span className={classes.detailPill}>
                  Costs {action.cost} legendary{" "}
                  {action.cost === 1 ? "action" : "actions"}
                </span>
              ) : null}
              <CompendiumRichText
                text={action.desc}
                className={classes.traitDetail}
              />
              {attacks.map((attack, attackIndex) => (
                <AttackDetail
                  attack={attack}
                  classes={classes}
                  key={`${attack.name ?? "attack"}-${attackIndex}`}
                />
              ))}
            </article>
          );
        })}
      </div>
    </section>
  );
}

export function CreatureDetail({
  entry,
  classes = {},
}: CreatureDetailProps) {
  const residual = entry.residual;
  const armorClass = entry.armor_class != null
    ? `${displayNumber(entry.armor_class)}${
        entry.armor_detail?.trim() ? ` (${entry.armor_detail.trim()})` : ""
      }`
    : null;
  const hitPoints = entry.hit_points != null
    ? `${displayNumber(entry.hit_points)}${
        entry.hit_dice?.trim() ? ` (${entry.hit_dice.trim()})` : ""
      }`
    : null;
  const speed = orderedNumbers(entry.speed, SPEED_ORDER, "ft.").replace(
    /, ([^,]+)$/,
    ", $1",
  );
  const senses = new Map<string, number>();
  for (const [key, label] of SENSE_KEYS) {
    const value = residual?.[key];
    if (value != null) senses.set(label, value);
  }
  Object.entries(entry.senses).forEach(([key, value]) => {
    const label = words(key);
    senses.set(label, value);
  });
  const facts: Array<[string, string | null]> = [
    ["Armor class", armorClass],
    ["Hit points", hitPoints],
    ["Alignment", entry.alignment?.trim() || null],
    [
      "Initiative",
      residual?.initiative_bonus != null
        ? signed(residual.initiative_bonus)
        : null,
    ],
    ["Speed", speed || null],
    ["Category", residual?.category?.trim() || null],
    ["Challenge rating", String(entry.cr)],
    [
      "Experience points",
      entry.experience_points != null
        ? `${displayNumber(entry.experience_points)} XP`
        : null,
    ],
    [
      "Environments",
      residual?.environments?.length
        ? residual.environments.map(({ name }) => name).join(", ")
        : null,
    ],
  ];
  const defenses: Array<[string, string | null]> = [
    [
      "Saving throws",
      titleMap(entry.saving_throws, true)
        .map(([label, value]) => `${label} ${value}`)
        .join(", ") || null,
    ],
    [
      "Skills",
      titleMap(entry.skill_bonuses)
        .map(([label, value]) => `${label} ${value}`)
        .join(", ") || null,
    ],
    [
      "Damage vulnerabilities",
      entry.damage_vulnerabilities
        ? `${entry.damage_vulnerabilities.charAt(0).toUpperCase()}${entry.damage_vulnerabilities.slice(1)}`
        : null,
    ],
    [
      "Damage resistances",
      entry.damage_resistances
        ? `${entry.damage_resistances.charAt(0).toUpperCase()}${entry.damage_resistances.slice(1)}`
        : null,
    ],
    [
      "Damage immunities",
      entry.damage_immunities
        ? `${entry.damage_immunities.charAt(0).toUpperCase()}${entry.damage_immunities.slice(1)}`
        : null,
    ],
    [
      "Condition immunities",
      entry.condition_immunities
        ? `${entry.condition_immunities.charAt(0).toUpperCase()}${entry.condition_immunities.slice(1)}`
        : null,
    ],
  ];
  const sections: CreatureActionSection[] = [
    { label: "Traits", entries: entry.traits },
    { label: "Actions", entries: entry.actions },
    { label: "Bonus actions", entries: entry.bonus_actions },
    { label: "Reactions", entries: entry.reactions },
    { label: "Legendary actions", entries: entry.legendary_actions },
  ];

  return (
    <>
      <FactList label="Creature facts" facts={facts} classes={classes} />

      <section className={classes.calloutBlock} aria-label="Ability scores">
        <h4 className={classes.sectionHeading}>Ability scores</h4>
        <dl
          className={classes.statGrid}
          role="group"
          aria-label="Ability scores"
        >
          {ABILITIES.map(({ key, label }) => {
            const score = entry.ability_scores[key];
            const modifier =
              residual?.modifiers?.[key] ?? modifierFor(score);
            return (
              <div className={classes.statTile} key={key}>
                <dt className={classes.statLabel}>{label}</dt>
                <dd className={classes.statValue}>
                  {displayNumber(score)} ({signed(modifier)})
                </dd>
              </div>
            );
          })}
        </dl>
      </section>

      <FactList
        label="Proficiencies and defenses"
        facts={defenses}
        classes={classes}
      />

      <FactList
        label="Senses and languages"
        facts={[
          [
            "Passive perception",
            entry.passive_perception != null
              ? displayNumber(entry.passive_perception)
              : null,
          ],
          [
            "Senses",
            [...senses]
              .map(
                ([label, value]) =>
                  `${label} ${displayNumber(value)} ft.`,
              )
              .join(", ") || null,
          ],
          ["Languages", entry.languages?.trim() || null],
        ]}
        classes={classes}
      />

      {sections.map((section) => (
        <ActionSection
          key={section.label}
          section={section}
          residualActions={residual?.actions}
          classes={classes}
        />
      ))}
    </>
  );
}
