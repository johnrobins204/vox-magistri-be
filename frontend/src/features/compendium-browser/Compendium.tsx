import { useState } from "react";
import styles from "../../styles/modules/Compendium.module.css";
import { ReferenceEntryCard } from "./components/ReferenceEntryCard";
import { COMPENDIUM_DOMAINS, COMPENDIUM_DOMAIN_REGISTRY } from "./domainRegistry";
import type { CompendiumDomain, CompendiumProps } from "./types";
import { useCompendiumBrowser } from "./useCompendiumBrowser";

export function Compendium({
  initialDomain = "species",
  onClose,
}: CompendiumProps) {
  const [domain, setDomain] = useState<CompendiumDomain>(initialDomain);
  const browser = useCompendiumBrowser(domain);
  const definition = COMPENDIUM_DOMAIN_REGISTRY[domain];
  const emptyLabel = definition.label.toLowerCase();

  return (
    <section
      className={`${styles.compendium} reference-browser campaign-workspace compact-controls`}
      aria-label="Compendium"
    >
      <header className={styles.compendiumHeader}>
        <h2>Compendium</h2>
        {onClose ? (
          <button type="button" className="button" onClick={onClose}>
            Close
          </button>
        ) : null}
      </header>
      <nav
        className={styles.compendiumDomains}
        aria-label="Compendium domains"
      >
        {COMPENDIUM_DOMAINS.map((candidate) => (
          <button
            key={candidate.key}
            type="button"
            className={`button ${styles.compendiumDomain}`}
            aria-pressed={domain === candidate.key}
            onClick={() => setDomain(candidate.key)}
          >
            {candidate.label}
          </button>
        ))}
      </nav>
      {browser.loading ? (
        <p className={styles.compendiumLoadingState} role="status">
          Loading {emptyLabel}…
        </p>
      ) : null}
      {browser.error ? (
        <p className={styles.compendiumErrorState} role="alert">
          {browser.error}{" "}
          <button type="button" className="button" onClick={browser.reload}>
            Retry
          </button>
        </p>
      ) : null}
      {!browser.loading && !browser.error ? (
        <>
          <input
            className={styles.compendiumSearch}
            type="search"
            aria-label={`Search ${domain}`}
            value={browser.query}
            onChange={(event) => browser.setQuery(event.target.value)}
          />
          <div className={`reference-results ${styles.compendiumResults}`}>
            {browser.total === 0 ? (
              <p className="reference-empty status-text" role="status">
                No {emptyLabel} available.
              </p>
            ) : browser.entries.length === 0 ? (
              <p className="reference-empty status-text" role="status">
                No {emptyLabel} match.
              </p>
            ) : (
              browser.entries.map((entry) => (
                <ReferenceEntryCard
                  key={entry.id}
                  catalog={domain}
                  entry={entry}
                />
              ))
            )}
          </div>
        </>
      ) : null}
    </section>
  );
}
