import type { EntityKind, WorldEntity } from "../../../types";
import { KIND_OPTIONS } from "../worldBuilderLogic";
import { CanonEntityCard } from "./CanonEntityCard";

interface CanonLoreTabProps {
  filteredLore: WorldEntity[];
  rejectedCount: number;
  searchQuery: string;
  kindFilter: EntityKind | "all";
  showRejected: boolean;
  busyId: string | null;
  confirmDeleteId: string | null;
  onSearchChange: (query: string) => void;
  onKindFilterChange: (kind: EntityKind | "all") => void;
  onToggleRejected: () => void;
  onOpenCreate: () => void;
  onRestore: (entity: WorldEntity) => void;
  onEdit: (entity: WorldEntity) => void;
  onRequestDelete: (entityId: string) => void;
  onConfirmDelete: (entityId: string) => void;
  onCancelDelete: () => void;
}

export function CanonLoreTab({
  filteredLore,
  rejectedCount,
  searchQuery,
  kindFilter,
  showRejected,
  busyId,
  confirmDeleteId,
  onSearchChange,
  onKindFilterChange,
  onToggleRejected,
  onOpenCreate,
  onRestore,
  onEdit,
  onRequestDelete,
  onConfirmDelete,
  onCancelDelete,
}: CanonLoreTabProps) {
  return (
    <div className="wb-canon">
      <div className="wb-toolbar">
        <input
          type="search"
          className="wb-search"
          value={searchQuery}
          placeholder="Search names, aliases, or notes…"
          onChange={(e) => onSearchChange(e.target.value)}
        />
        <button type="button" className="button" onClick={onOpenCreate}>
          + New Entry
        </button>
      </div>

      <div className="wb-filter-bar">
        <div className="wb-filter-pills">
          <button
            type="button"
            className={`wb-pill filter-pill ${kindFilter === "all" ? "active" : ""}`}
            onClick={() => onKindFilterChange("all")}
          >
            All
          </button>
          {KIND_OPTIONS.map((opt) => (
            <button
              key={opt.value}
              type="button"
              className={`wb-pill filter-pill ${kindFilter === opt.value ? "active" : ""}`}
              onClick={() => onKindFilterChange(opt.value)}
            >
              {opt.label}
            </button>
          ))}
        </div>

        {rejectedCount > 0 && (
          <button
            type="button"
            className={`wb-pill filter-pill wb-rejected-toggle ${showRejected ? "active" : ""}`}
            onClick={onToggleRejected}
          >
            Rejected ({rejectedCount})
          </button>
        )}
      </div>

      {filteredLore.length === 0 ? (
        <div className="wb-empty">
          <p>No lore entries match the current filters.</p>
        </div>
      ) : (
        <div className="wb-entity-list">
          {filteredLore.map((entity) => (
            <CanonEntityCard
              key={entity.id}
              entity={entity}
              isBusy={busyId === entity.id}
              isConfirmingDelete={confirmDeleteId === entity.id}
              onRestore={onRestore}
              onEdit={onEdit}
              onRequestDelete={onRequestDelete}
              onConfirmDelete={onConfirmDelete}
              onCancelDelete={onCancelDelete}
            />
          ))}
        </div>
      )}
    </div>
  );
}
