import { useEffect, useMemo, useRef, useState } from "react";
import styles from "../../styles/modules/Compendium.module.css";
import { CompendiumDetail } from "./components/CompendiumDetail";
import { CompendiumNavigator } from "./components/CompendiumNavigator";
import { COMPENDIUM_DOMAINS, COMPENDIUM_DOMAIN_REGISTRY } from "./domainRegistry";
import { buildNavigatorGroups } from "./navigatorModel";
import type {
  CompendiumDomain,
  CompendiumModuleClasses,
  CompendiumProps,
} from "./types";
import { useCompendiumBrowser } from "./useCompendiumBrowser";

type Pane = "list" | "detail";

export function Compendium({
  initialDomain = "species",
  onClose,
}: CompendiumProps) {
  const [domain, setDomain] = useState<CompendiumDomain>(initialDomain);
  const [selectedId, setSelectedId] = useState<string | null>(null);
  const [pane, setPane] = useState<Pane>("list");
  const [expanded, setExpanded] = useState<Set<string>>(new Set());
  const navigatorRef = useRef<HTMLElement>(null);
  const headingRef = useRef<HTMLHeadingElement>(null);
  const restoreEntryFocus = useRef(false);
  const browser = useCompendiumBrowser(domain);
  const definition = COMPENDIUM_DOMAIN_REGISTRY[domain];
  const emptyLabel = definition.label.toLowerCase();
  const groups = useMemo(
    () => buildNavigatorGroups(domain, browser.entries, browser.all),
    [browser.all, browser.entries, domain],
  );
  const selectedEntry =
    browser.all.find((entry) => entry.id === selectedId) ?? null;
  const classes = styles as unknown as CompendiumModuleClasses;

  useEffect(() => {
    setSelectedId(null);
    setExpanded(new Set());
    setPane("list");
  }, [domain]);

  useEffect(() => {
    if (browser.query.trim()) {
      setExpanded(new Set(groups.map((group) => group.key)));
      return;
    }

    const selectedGroup = groups.find((group) =>
      group.items.some((entry) => entry.id === selectedId),
    );
    setExpanded(selectedGroup ? new Set([selectedGroup.key]) : new Set());
  }, [browser.query, groups, selectedId]);

  useEffect(() => {
    if (
      pane === "detail" &&
      selectedId &&
      navigatorRef.current?.getClientRects().length === 0
    ) {
      headingRef.current?.focus();
    }
  }, [pane, selectedId]);

  useEffect(() => {
    if (pane !== "list" || !restoreEntryFocus.current) return;
    restoreEntryFocus.current = false;

    const entryButton = Array.from(
      navigatorRef.current?.querySelectorAll<HTMLButtonElement>(
        "button[data-entry-id]",
      ) ?? [],
    ).find((button) => button.dataset.entryId === selectedId);
    entryButton?.focus();
  }, [pane, selectedId]);

  function changeDomain(nextDomain: CompendiumDomain) {
    setSelectedId(null);
    setExpanded(new Set());
    setPane("list");
    setDomain(nextDomain);
  }

  function toggleGroup(key: string) {
    setExpanded((current) => {
      const next = new Set(current);
      if (next.has(key)) next.delete(key);
      else next.add(key);
      return next;
    });
  }

  function selectEntry(id: string) {
    setSelectedId(id);
    setPane("detail");
  }

  function backToList() {
    restoreEntryFocus.current = true;
    if (browser.query.trim()) {
      const selectedGroup = buildNavigatorGroups(
        domain,
        browser.all,
        browser.all,
      ).find((group) =>
        group.items.some((entry) => entry.id === selectedId),
      );
      browser.setQuery("");
      setExpanded(selectedGroup ? new Set([selectedGroup.key]) : new Set());
    }
    setPane("list");
  }

  let status = "";
  if (!browser.loading && !browser.error) {
    if (browser.total === 0) {
      status = `No ${emptyLabel} available.`;
    } else if (browser.entries.length === 0) {
      status = `No ${emptyLabel} match.`;
    } else if (browser.query.trim()) {
      status = `Showing ${browser.entries.length} of ${browser.total} ${emptyLabel}.`;
    }
  }

  return (
    <section
      className={`${styles.compendium} campaign-workspace compact-controls`}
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
      <nav className={styles.compendiumDomains} aria-label="Compendium domains">
        {COMPENDIUM_DOMAINS.map((candidate) => (
          <button
            key={candidate.key}
            type="button"
            className={`button ${styles.compendiumDomain}`}
            aria-pressed={domain === candidate.key}
            onClick={() => changeDomain(candidate.key)}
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
          <p className={classes.compendiumStatus} role="status">
            {status}
          </p>
          <div className={classes.compendiumLayout} data-pane={pane}>
            <div>
              <CompendiumNavigator
                domain={domain}
                label={definition.label}
                groups={groups}
                all={browser.all}
                expanded={expanded}
                selectedId={selectedId}
                classes={classes}
                navRef={navigatorRef}
                onToggleGroup={toggleGroup}
                onSelect={selectEntry}
              />
            </div>
            <div>
              <CompendiumDetail
                domain={domain}
                label={emptyLabel}
                entry={selectedEntry}
                classes={classes}
                headingRef={headingRef}
                onBack={backToList}
              />
            </div>
          </div>
        </>
      ) : null}
    </section>
  );
}

// The tile-era styles.compendiumResults hook is intentionally not applied.
