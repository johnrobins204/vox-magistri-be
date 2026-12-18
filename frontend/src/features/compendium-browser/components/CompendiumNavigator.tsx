import type { RefObject } from "react";
import {
  summarizeEntry,
  type NavigatorGroup,
  type NavigatorItem,
} from "../navigatorModel";
import type {
  CompendiumDomain,
  CompendiumEntry,
  CompendiumModuleClasses,
} from "../types";

interface CompendiumNavigatorProps {
  domain: CompendiumDomain;
  label: string;
  groups: NavigatorGroup[];
  all: CompendiumEntry[];
  expanded: Set<string>;
  selectedKey: string | null;
  classes: CompendiumModuleClasses;
  navRef: RefObject<HTMLElement>;
  onToggleGroup: (key: string) => void;
  onSelect: (item: NavigatorItem) => void;
}

const SOURCE_LABELS: Record<string, string> = {
  "Monstrous Menagerie": "A5E",
  "5e 2024 Rules": "5.5e",
  "5e 2014 Rules": "5e",
  "Black Flag SRD": "BFRD",
  "Tome of Beasts": "ToB",
  "Tome of Beasts 1 (2023 Edition)": "ToB '23",
  "Tome of Beasts 2": "ToB 2",
  "Tome of Beasts 3": "ToB 3",
  "Creature Codex": "CC",
};

function shortSourceTag(entry: CompendiumEntry): string | null {
  const raw =
    "source" in entry && typeof entry.source === "string"
      ? entry.source.trim()
      : "";
  if (!raw) return null;
  if (SOURCE_LABELS[raw]) return SOURCE_LABELS[raw];
  return raw.length > 10 ? raw.slice(0, 10).trim() + "…" : raw;
}

export function CompendiumNavigator({
  domain,
  label,
  groups,
  all,
  expanded,
  selectedKey,
  classes,
  navRef,
  onToggleGroup,
  onSelect,
}: CompendiumNavigatorProps) {
  function entryList(group: NavigatorGroup, listId?: string) {
    return (
      <ul id={listId} className={classes.compendiumEntryList}>
        {group.items.map((entry) => {
          const summary = summarizeEntry(domain, entry, all);
          const sourceTag = domain === "creatures" ? shortSourceTag(entry) : null;
          return (
            <li key={entry.key}>
              <button
                type="button"
                className={classes.compendiumEntry}
                data-entry-id={entry.key}
                aria-current={entry.key === selectedKey ? "true" : undefined}
                onClick={() => onSelect(entry)}
              >
                <span>{entry.name}</span>{" "}
                {summary || sourceTag ? (
                  <span className={classes.compendiumEntrySummary}>
                    {summary}
                    {summary && sourceTag ? " · " : ""}
                    {sourceTag ? (
                      <span className={classes.compendiumEntrySource}>
                        {sourceTag}
                      </span>
                    ) : null}
                  </span>
                ) : null}
              </button>
            </li>
          );
        })}
      </ul>
    );
  }

  return (
    <nav
      ref={navRef}
      className={classes.compendiumNavigator}
      aria-label={`${label} entries`}
    >
      <ul>
        {groups.map((group, index) => {
          if (group.label === null) {
            return (
              <li key={group.key} className={classes.compendiumGroup}>
                {entryList(group)}
              </li>
            );
          }

          const listId = `compendium-${domain}-group-${index}`;
          const isExpanded = expanded.has(group.key);
          return (
            <li key={group.key} className={classes.compendiumGroup}>
              <button
                type="button"
                className={classes.compendiumGroupToggle}
                aria-expanded={isExpanded}
                aria-controls={listId}
                onClick={() => onToggleGroup(group.key)}
              >
                <span>{group.label}</span>{" "}
                <span>({group.items.length})</span>
              </button>
              {isExpanded ? entryList(group, listId) : null}
            </li>
          );
        })}
      </ul>
    </nav>
  );
}
