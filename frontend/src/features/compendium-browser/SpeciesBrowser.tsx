import "../../styles/modules/SpeciesBrowserModal.module.css";
import { SpeciesCard } from "./components/SpeciesCard";
import {
  matchesSpeciesEditionFilter,
  SPECIES_EDITION_FILTERS,
} from "./compendiumBrowserLogic";
import type { SpeciesBrowserProps } from "./types";
import { useSpeciesBrowser } from "./useCompendiumBrowser";

export function SpeciesBrowser({
  species,
  onPick,
  onClose,
}: SpeciesBrowserProps) {
  const { query, filter, visible, groups, setQuery, setFilter } =
    useSpeciesBrowser(species, onClose);

  return (
    <div
      className="modal-backdrop"
      onClick={(event) => {
        event.stopPropagation();
        onClose();
      }}
    >
      <div
        className="modal panel species-browser"
        role="dialog"
        aria-modal="true"
        aria-label="Species Browser"
        onClick={(event) => event.stopPropagation()}
      >
        <header className="modal-header">
          <span className="modal-icon" aria-hidden="true">
            ❧
          </span>
          <h2>Species Browser</h2>
          <span className="species-count meta-count">
            {visible.length} of {species.length}
          </span>
          <button
            type="button"
            className="ghost modal-close"
            onClick={onClose}
            aria-label="Close"
          >
            ✕
          </button>
        </header>

        <div className="species-toolbar">
          <label className="form-field">
            <span>Search by name</span>
            <input
              type="search"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              placeholder="Aasimar"
              maxLength={40}
              autoFocus
            />
          </label>
          <div
            className="species-filters"
            role="group"
            aria-label="Filter by edition"
          >
            {SPECIES_EDITION_FILTERS.map((f) => (
              <button
                key={f.key}
                type="button"
                className="species-filter filter-pill"
                aria-pressed={filter === f.key}
                onClick={() => setFilter(f.key)}
              >
                {f.label}
                <span className="species-filter-count meta-text">
                  {
                    species.filter((s) =>
                      matchesSpeciesEditionFilter(s, f.key),
                    ).length
                  }
                </span>
              </button>
            ))}
          </div>
        </div>

        <div className="species-scroll scroll-area">
          {species.length === 0 ? (
            <p className="empty-state">No species on file.</p>
          ) : groups.length === 0 ? (
            <p className="empty-state">No species match.</p>
          ) : (
            groups.map((g) => (
              <section key={g.key} className="species-group">
                <h3 className="creator-section">
                  {g.heading} · {g.items.length}
                </h3>
                <ul className="species-cards">
                  {g.items.map((s) => (
                    <SpeciesCard key={s.id} species={s} onPick={onPick} />
                  ))}
                </ul>
              </section>
            ))
          )}
        </div>
      </div>
    </div>
  );
}
