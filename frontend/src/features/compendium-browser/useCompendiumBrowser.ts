import { useCallback, useEffect, useMemo, useState } from "react";
import { useRef } from "react";
import { getCreatures, getRules } from "../../shared/lib/api";
import type { Species } from "../../types";
import { COMPENDIUM_DOMAIN_REGISTRY } from "./domainRegistry";
import {
  filterReferenceEntries,
  filterSpeciesList,
  groupVisibleSpecies,
} from "./compendiumBrowserLogic";
import type {
  CompendiumDomain,
  CompendiumEntry,
  SpeciesEditionFilter,
} from "./types";

export function useCompendiumBrowser(domain: CompendiumDomain) {
  return useCatalogBrowser(COMPENDIUM_DOMAIN_REGISTRY[domain].load, domain);
}

function useCatalogBrowser(
  load: () => Promise<CompendiumEntry[]>,
  key: string = load.name,
) {
  const [entries, setEntries] = useState<CompendiumEntry[]>([]);
  const [query, setQuery] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [loadedKey, setLoadedKey] = useState(key);
  const requestId = useRef(0);

  const reload = useCallback(() => {
    const currentRequest = ++requestId.current;
    setLoadedKey(key);
    setLoading(true);
    setError("");
    setEntries([]);

    load()
      .then((loaded) => {
        if (currentRequest === requestId.current) setEntries(loaded);
      })
      .catch((caught) => {
        if (currentRequest === requestId.current) {
          setError(
            caught instanceof Error ? caught.message : "Reference unavailable",
          );
        }
      })
      .finally(() => {
        if (currentRequest === requestId.current) setLoading(false);
      });
  }, [key, load]);

  useEffect(() => {
    setQuery("");
    reload();
    return () => {
      requestId.current += 1;
    };
  }, [reload]);

  const visibleEntries = useMemo(
    () => filterReferenceEntries(loadedKey === key ? entries : [], query),
    [entries, key, loadedKey, query],
  );
  const currentCatalog = loadedKey === key;

  return {
    query,
    loading: currentCatalog ? loading : true,
    error: currentCatalog ? error : "",
    all: currentCatalog ? entries : [],
    entries: visibleEntries,
    total: currentCatalog ? entries.length : 0,
    setQuery,
    reload,
  };
}

export function useReferenceBrowser(catalog: "rules" | "creatures") {
  const load = catalog === "rules" ? getRules : getCreatures;
  return useCatalogBrowser(load);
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
