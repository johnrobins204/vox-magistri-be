import React, { useEffect, useMemo, useState } from "react";
import { getCreatures, getRules } from "../../shared/lib/api";
import type { Creature, Rule } from "../../types";

export interface ReferenceBrowserProps {
  catalog: "rules" | "creatures";
  onClose: () => void;
}

export const ReferenceBrowser: React.FC<ReferenceBrowserProps> = ({
  catalog,
  onClose,
}) => {
  const [rules, setRules] = useState<Rule[]>([]);
  const [creatures, setCreatures] = useState<Creature[]>([]);
  const [query, setQuery] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const reload = React.useCallback(() => {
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

  const entries = useMemo(() => {
    const source = catalog === "rules" ? rules : creatures;
    const trimmed = query.trim().toLowerCase();
    if (!trimmed) return source;
    return source.filter((entry) =>
      `${entry.name} ${entry.id}`.toLowerCase().includes(trimmed),
    );
  }, [catalog, rules, creatures, query]);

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
              <article key={entry.id}>
                <h3>{entry.name}</h3>
                {catalog === "rules" ? (
                  <p>{(entry as Rule).description}</p>
                ) : (
                  <p>
                    CR {(entry as Creature).cr}
                    {(entry as Creature).armor_class != null
                      ? ` · AC ${(entry as Creature).armor_class}`
                      : ""}
                    {(entry as Creature).hit_points != null
                      ? ` · HP ${(entry as Creature).hit_points}`
                      : ""}
                  </p>
                )}
              </article>
            ))}
          </div>
        </>
      ) : null}
    </div>
  );
};
