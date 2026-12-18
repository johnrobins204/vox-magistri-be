import { useEffect, useState, type RefObject } from "react";
import { ReferenceEntryCard } from "./ReferenceEntryCard";
import { CreatureNarrativePane } from "./CreatureNarrativePane";
import type {
  CompendiumDomain,
  CompendiumEntry,
  CompendiumModuleClasses,
} from "../types";

interface CompendiumDetailProps {
  domain: CompendiumDomain;
  label: string;
  entry: CompendiumEntry | null;
  variants: CompendiumEntry[];
  selectionKey: string | null;
  classes: CompendiumModuleClasses;
  headingRef: RefObject<HTMLHeadingElement>;
  onSelectVariant: (id: string) => void;
  onBack: () => void;
}

export function CompendiumDetail({
  domain,
  label,
  entry,
  variants,
  selectionKey,
  classes,
  headingRef,
  onSelectVariant,
  onBack,
}: CompendiumDetailProps) {
  const [detailTab, setDetailTab] = useState<"canon" | "narrative">("canon");
  const narrativeCreatureId = variants[0]?.id ?? entry?.id ?? "";

  useEffect(() => {
    setDetailTab("canon");
  }, [selectionKey, domain]);

  const isCreature = domain === "creatures" && entry !== null;

  return (
    <section className={classes.compendiumDetail} aria-label="Entry detail">
      {entry ? (
        <>
          <button
            type="button"
            className={`button ${classes.compendiumDetailBack}`}
            onClick={onBack}
          >
            Back to {label} list
          </button>
          {variants.length > 1 ? (
            <fieldset aria-label="Edition">
              {variants.map((variant) => (
                <label key={variant.id}>
                  <input
                    type="radio"
                    name="compendium-edition"
                    value={variant.id}
                    checked={variant.id === entry.id}
                    onChange={() => onSelectVariant(variant.id)}
                  />
                  {variant.edition}
                </label>
              ))}
            </fieldset>
          ) : null}
          {isCreature ? (
            <div className={classes.compendiumDetailTabs} role="tablist" aria-label="Creature detail">
              <button
                type="button"
                role="tab"
                className={classes.compendiumDetailTab}
                aria-selected={detailTab === "canon"}
                onClick={() => setDetailTab("canon")}
              >
                Canon
              </button>
              <button
                type="button"
                role="tab"
                className={classes.compendiumDetailTab}
                aria-selected={detailTab === "narrative"}
                onClick={() => setDetailTab("narrative")}
              >
                AI narrative
              </button>
            </div>
          ) : null}
          {detailTab === "canon" || !isCreature ? (
            <div role={isCreature ? "tabpanel" : undefined}>
              <ReferenceEntryCard
                catalog={domain}
                entry={entry}
                headingRef={headingRef}
                classes={classes}
              />
            </div>
          ) : (
            <div role="tabpanel">
              <CreatureNarrativePane creatureId={narrativeCreatureId} classes={classes} />
            </div>
          )}
        </>
      ) : (
        <p className={classes.compendiumDetailPlaceholder}>
          Select an entry to see its details.
        </p>
      )}
    </section>
  );
}
