import type { RefObject } from "react";
import { summarizeEntry, type NavigatorGroup } from "../navigatorModel";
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
  selectedId: string | null;
  classes: CompendiumModuleClasses;
  navRef: RefObject<HTMLElement>;
  onToggleGroup: (key: string) => void;
  onSelect: (id: string) => void;
}

export function CompendiumNavigator({
  domain,
  label,
  groups,
  all,
  expanded,
  selectedId,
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
          return (
            <li key={entry.id}>
              <button
                type="button"
                className={classes.compendiumEntry}
                data-entry-id={entry.id}
                aria-current={entry.id === selectedId ? "true" : undefined}
                onClick={() => onSelect(entry.id)}
              >
                <span>{entry.name}</span>{" "}
                {summary ? (
                  <span className={classes.compendiumEntrySummary}>{summary}</span>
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
