import type React from "react";
import { ReferenceEntryCard } from "./components/ReferenceEntryCard";
import type { ReferenceBrowserProps } from "./types";
import { useReferenceBrowser } from "./useCompendiumBrowser";

export const ReferenceBrowser: React.FC<ReferenceBrowserProps> = ({
  catalog,
  onClose,
}) => {
  const { query, loading, error, entries, setQuery, reload } =
    useReferenceBrowser(catalog);

  return (
    <div
      className="reference-browser campaign-workspace compact-controls"
      aria-label={`${catalog === "rules" ? "Rules" : "Creatures"} reference`}
    >
      <div>
        <strong>{catalog === "rules" ? "Rules" : "Creatures"}</strong>
        <button type="button" className="button" onClick={onClose}>
          Close
        </button>
      </div>
      {loading ? <p role="status">Loading reference…</p> : null}
      {error ? (
        <p role="alert">
          {error}{" "}
          <button type="button" className="button" onClick={reload}>
            Retry
          </button>
        </p>
      ) : null}
      {!loading && !error ? (
        <>
          <input
            type="search"
            aria-label={`Search ${catalog}`}
            value={query}
            onChange={(event) => setQuery(event.target.value)}
          />
          <div className="reference-results">
            {entries.length === 0 ? (
              <p className="reference-empty status-text" role="status">
                {query.trim()
                  ? `No ${catalog === "rules" ? "rules" : "creatures"} match.`
                  : `No ${catalog === "rules" ? "rules" : "creatures"} available.`}
              </p>
            ) : null}
            {entries.map((entry) => (
              <ReferenceEntryCard
                key={entry.id}
                catalog={catalog}
                entry={entry}
              />
            ))}
          </div>
        </>
      ) : null}
    </div>
  );
};
