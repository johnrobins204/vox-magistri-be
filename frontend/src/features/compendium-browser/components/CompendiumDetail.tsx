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
  classes: CompendiumModuleClasses;
  headingRef: RefObject<HTMLHeadingElement>;
  onBack: () => void;
}

export function CompendiumDetail({
  domain,
  label,
  entry,
  classes,
  headingRef,
  onBack,
}: CompendiumDetailProps) {
  const [detailTab, setDetailTab] = useState<"canon" | "narrative">("canon");

  useEffect(() => {
    setDetailTab("canon");
  }, [entry?.id, domain]);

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
              <CreatureNarrativePane creatureId={entry.id} classes={classes} />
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
