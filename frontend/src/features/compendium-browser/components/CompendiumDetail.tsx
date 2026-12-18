import type { RefObject } from "react";
import { ReferenceEntryCard } from "./ReferenceEntryCard";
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
          <ReferenceEntryCard
            catalog={domain}
            entry={entry}
            headingRef={headingRef}
          />
        </>
      ) : (
        <p className={classes.compendiumDetailPlaceholder}>
          Select an entry to see its details.
        </p>
      )}
    </section>
  );
}
