import { useEffect, useMemo, useRef, useState } from "react";
import styles from "../../styles/modules/Compendium.module.css";
import { CompendiumDetail } from "./components/CompendiumDetail";
import { CompendiumNavigator } from "./components/CompendiumNavigator";
import { COMPENDIUM_DOMAINS, COMPENDIUM_DOMAIN_REGISTRY } from "./domainRegistry";
import {
  buildNavigatorGroups,
  type NavigatorItem,
} from "./navigatorModel";
import type {
  CompendiumDomain,
  CompendiumEntry,
  CompendiumModuleClasses,
  CompendiumProps,
} from "./types";
import { useCompendiumBrowser } from "./useCompendiumBrowser";

type Pane = "list" | "detail";

function getEntrySource(entry: CompendiumEntry): string {
  const candidate = entry as { source?: string | null; publisher?: string | null };
  return candidate.source?.trim() || candidate.publisher?.trim() || "";
}

export function Compendium({
  initialDomain = "species",
  onClose,
}: CompendiumProps) {
  const [domain, setDomain] = useState<CompendiumDomain>(initialDomain);
  const [selectedKey, setSelectedKey] = useState<string | null>(null);
  const [selectedVariantId, setSelectedVariantId] = useState<string | null>(null);
  const [pane, setPane] = useState<Pane>("list");
  const [expanded, setExpanded] = useState<Set<string>>(new Set());
  const [sourceFilter, setSourceFilter] = useState<string>("all");
  const navigatorRef = useRef<HTMLElement>(null);
  const headingRef = useRef<HTMLHeadingElement>(null);
  const restoreEntryFocus = useRef(false);
  const browser = useCompendiumBrowser(domain);
  const definition = COMPENDIUM_DOMAIN_REGISTRY[domain];
  const emptyLabel = definition.label.toLowerCase();

  const availableSources = useMemo(() => {
    const unique = new Set<string>();
    for (const entry of browser.all) {
      const value = getEntrySource(entry);
      if (value) unique.add(value);
    }
    return [...unique].sort((a, b) => a.localeCompare(b));
  }, [browser.all]);

  const filteredEntries = useMemo(() => {
    if (sourceFilter === "all") return browser.entries;
    return browser.entries.filter(
      (entry) => getEntrySource(entry) === sourceFilter,
    );
  }, [browser.entries, sourceFilter]);

  const groups = useMemo(
    () => buildNavigatorGroups(domain, filteredEntries, browser.all),
    [browser.all, domain, filteredEntries],
  );
  const allGroups = useMemo(
    () => buildNavigatorGroups(domain, browser.all),
    [browser.all, domain],
  );
  const selectedItem =
    allGroups
      .flatMap((group) => group.items)
      .find((item) => item.key === selectedKey) ?? null;
  const selectedEntry =
    selectedItem?.variants.find((entry) => entry.id === selectedVariantId) ??
    selectedItem?.current ??
    null;
  const classes = styles as unknown as CompendiumModuleClasses;

  useEffect(() => {
    setSelectedKey(null);
    setSelectedVariantId(null);
    setExpanded(new Set());
    setSourceFilter("all");
    setPane("list");
  }, [domain]);

  useEffect(() => {
    if (browser.query.trim() || sourceFilter !== "all") {
      setExpanded(new Set(groups.map((group) => group.key)));
      return;
    }

    const selectedGroup = groups.find((group) =>
      group.items.some((item) => item.key === selectedKey),
    );
    setExpanded(selectedGroup ? new Set([selectedGroup.key]) : new Set());
  }, [browser.query, groups, selectedKey, sourceFilter]);

  useEffect(() => {
    if (
      pane === "detail" &&
      selectedKey &&
      navigatorRef.current?.getClientRects().length === 0
    ) {
      headingRef.current?.focus();
    }
  }, [pane, selectedKey]);

  useEffect(() => {
    if (pane !== "list" || !restoreEntryFocus.current) return;
    restoreEntryFocus.current = false;

    const entryButton = Array.from(
      navigatorRef.current?.querySelectorAll<HTMLButtonElement>(
        "button[data-entry-id]",
      ) ?? [],
    ).find((button) => button.dataset.entryId === selectedKey);
    entryButton?.focus();
  }, [pane, selectedKey]);

  function changeDomain(nextDomain: CompendiumDomain) {
    setSelectedKey(null);
    setSelectedVariantId(null);
    setExpanded(new Set());
    setSourceFilter("all");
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

  function selectEntry(item: NavigatorItem) {
    setSelectedKey(item.key);
    setSelectedVariantId(item.current.id);
    setPane("detail");
  }

  function backToList() {
    restoreEntryFocus.current = true;
    if (browser.query.trim()) {
      const selectedGroup = allGroups.find((group) =>
        group.items.some((item) => item.key === selectedKey),
      );
      browser.setQuery("");
      setExpanded(selectedGroup ? new Set([selectedGroup.key]) : new Set());
    }
    setPane("list");
  }

  const isFiltered = Boolean(browser.query.trim()) || sourceFilter !== "all";
  let status = "";
  if (!browser.loading && !browser.error) {
    if (browser.total === 0) {
      status = `No ${emptyLabel} available.`;
    } else if (filteredEntries.length === 0) {
      status = `No ${emptyLabel} match.`;
    } else if (isFiltered) {
      status = `Showing ${filteredEntries.length} of ${browser.total} ${emptyLabel}.`;
    }
  }

  return (
    <section
      className={`${styles.compendium} campaign-workspace compact-controls`}
      aria-label="Compendium"
    >
      {onClose ? (
        <header className={styles.compendiumHeader}>
          <button type="button" className="button" onClick={onClose}>
            Close
          </button>
        </header>
      ) : null}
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
          <div className={styles.compendiumControls}>
            <div className={styles.compendiumSearchWrap}>
              <svg
                className={styles.compendiumSearchIcon}
                viewBox="0 0 20 20"
                fill="none"
                stroke="currentColor"
                strokeWidth="1.75"
                strokeLinecap="round"
                strokeLinejoin="round"
                aria-hidden="true"
              >
                <circle cx="9" cy="9" r="6" />
                <path d="m17 17-3.5-3.5" />
              </svg>
              <input
                className={styles.compendiumSearch}
                type="search"
                aria-label={`Search ${domain}`}
                placeholder={`Search ${emptyLabel}`}
                value={browser.query}
                onChange={(event) => browser.setQuery(event.target.value)}
              />
            </div>
            {availableSources.length > 1 ? (
              <select
                className={styles.compendiumSourceFilter}
                aria-label="Filter by source"
                value={sourceFilter}
                onChange={(event) => setSourceFilter(event.target.value)}
              >
                <option value="all">All sources</option>
                {availableSources.map((source) => (
                  <option key={source} value={source}>
                    {source}
                  </option>
                ))}
              </select>
            ) : null}
          </div>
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
                selectedKey={selectedKey}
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
                variants={selectedItem?.variants ?? []}
                selectionKey={selectedItem?.key ?? null}
                classes={classes}
                headingRef={headingRef}
                onSelectVariant={setSelectedVariantId}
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
