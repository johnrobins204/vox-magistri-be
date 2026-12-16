import { useCallback, useEffect, useMemo, useState } from "react";
import { getCreatures, getRules } from "../../shared/lib/api";
import type { Creature, Rule, Species } from "../../types";
import {
  filterReferenceEntries,
  filterSpeciesList,
  groupVisibleSpecies,
} from "./compendiumBrowserLogic";
import type { SpeciesEditionFilter } from "./types";

export function useReferenceBrowser(catalog: "rules" | "creatures") {
  const [rules, setRules] = useState<Rule[]>([]);
  const [creatures, setCreatures] = useState<Creature[]>([]);
  const [query, setQuery] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const reload = useCallback(() => {
    setLoading(true);
    setError("");
    const request = catalog === "rules" ? getRules() : getCreatures();
    request
      .then((entries) => {
        if (catalog === "rules") setRules(entries as Rule[]);
        else setCreatures(entries as Creature[]);
      })
      .catch((caught) =>
        setError(
          caught instanceof Error ? caught.message : "Reference unavailable",
        ),
      )
      .finally(() => setLoading(false));
  }, [catalog]);

  useEffect(() => {
    setQuery("");
    reload();
  }, [reload]);

  const entries = useMemo(
    () =>
      catalog === "rules"
        ? filterReferenceEntries(rules, query)
        : filterReferenceEntries(creatures, query),
    [catalog, rules, creatures, query],
  );

  return {
    query,
    loading,
    error,
    entries,
    setQuery,
    reload,
  };
}

export function useSpeciesBrowser(species: Species[], onClose: () => void) {
  const [query, setQuery] = useState("");
  const [filter, setFilter] = useState<SpeciesEditionFilter>("all");

  useEffect(() => {
    const onEscape = (event: KeyboardEvent) => {
      if (event.key === "Escape") onClose();
    };
    document.addEventListener("keydown", onEscape);
    return () => document.removeEventListener("keydown", onEscape);
  }, [onClose]);

  const visible = useMemo(
    () => filterSpeciesList(species, query, filter),
    [species, query, filter],
  );

  const groups = useMemo(() => groupVisibleSpecies(visible), [visible]);

  return {
    query,
    filter,
    visible,
    groups,
    setQuery,
    setFilter,
  };
}
