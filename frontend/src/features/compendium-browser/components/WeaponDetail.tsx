import type { Weapon, WeaponPropertyDetail } from "../../../types";
import type { ReferenceEntryCardProps } from "../types";
import { CompendiumRichText } from "./CompendiumRichText";

interface WeaponDetailProps {
  entry: Weapon;
  classes?: ReferenceEntryCardProps["classes"];
}

interface DisplayProperty {
  name: string;
  detail: string | null;
  type: string | null;
  desc: string | null;
}

function mergeProperties(
  entry: Weapon,
): DisplayProperty[] {
  const residual = new Map<string, WeaponPropertyDetail>(
    (entry.residual?.properties ?? []).map((item) => [
      item.property.name.toLowerCase(),
      item,
    ]),
  );
  const names = [
    ...entry.properties,
    ...(entry.residual?.properties ?? [])
      .map(({ property }) => property.name)
      .filter(
        (name) =>
          !entry.properties.some(
            (existing) => existing.toLowerCase() === name.toLowerCase(),
          ),
      ),
  ];

  return names.map((name) => {
    const retained = residual.get(name.toLowerCase());
    return {
      name: retained?.property.name ?? name,
      detail: retained?.detail ?? null,
      type: retained?.property.type ?? null,
      desc: retained?.property.desc ?? null,
    };
  });
}

export function WeaponDetail({ entry, classes = {} }: WeaponDetailProps) {
  const category = entry.is_improvised
    ? "Improvised"
    : entry.is_simple
      ? "Simple"
      : "Martial";
  const damage = [entry.damage_dice, entry.damage_type].filter(Boolean).join(" ");
  const range =
    entry.range > 0
      ? [
          entry.long_range > 0
            ? `${entry.range}/${entry.long_range}`
            : `${entry.range}`,
          entry.distance_unit,
        ]
          .filter(Boolean)
          .join(" ")
      : null;
  const facts = [
    ["Category", category],
    ["Damage", damage || null],
    ["Range", range],
  ].filter((fact): fact is [string, string] => Boolean(fact[1]));
  const properties = mergeProperties(entry);

  return (
    <>
      <dl
        className={classes.traitList}
        role="group"
        aria-label="Weapon facts"
      >
        {facts.map(([label, value]) => (
          <div className={classes.traitItem} key={label}>
            <dt className={classes.traitName}>{label}</dt>
            <dd className={classes.traitDetail}>{value}</dd>
          </div>
        ))}
      </dl>

      {properties.length > 0 ? (
        <section
          className={classes.calloutBlock}
          aria-label="Weapon properties"
        >
          <h4 className={classes.sectionHeading}>Weapon properties</h4>
          <div className={classes.traitList}>
            {properties.map((property, index) => (
              <section
                className={classes.traitItem}
                aria-label={property.name}
                role="group"
                key={`${property.name}-${index}`}
              >
                <h5 className={classes.traitName}>{property.name}</h5>
                <dl>
                  {property.type ? (
                    <div>
                      <dt>Type</dt>
                      <dd>{property.type}</dd>
                    </div>
                  ) : null}
                  {property.desc ? (
                    <div>
                      <dt>Meaning</dt>
                      <dd>
                        <CompendiumRichText
                          text={property.desc}
                          className={classes.entryCardProse}
                        />
                      </dd>
                    </div>
                  ) : null}
                  {property.detail ? (
                    <div>
                      <dt>Record detail</dt>
                      <dd>
                        <CompendiumRichText
                          text={property.detail}
                          className={classes.entryCardProse}
                        />
                      </dd>
                    </div>
                  ) : null}
                </dl>
              </section>
            ))}
          </div>
        </section>
      ) : null}
    </>
  );
}
