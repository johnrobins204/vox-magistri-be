import type { WorldEntity } from "../../../types";
import { KIND_LABELS } from "../worldBuilderLogic";

interface CanonEntityCardProps {
  entity: WorldEntity;
  isBusy: boolean;
  isConfirmingDelete: boolean;
  onRestore: (entity: WorldEntity) => void;
  onEdit: (entity: WorldEntity) => void;
  onRequestDelete: (entityId: string) => void;
  onConfirmDelete: (entityId: string) => void;
  onCancelDelete: () => void;
}

export function CanonEntityCard({
  entity,
  isBusy,
  isConfirmingDelete,
  onRestore,
  onEdit,
  onRequestDelete,
  onConfirmDelete,
  onCancelDelete,
}: CanonEntityCardProps) {
  const isRejected = entity.status === "rejected";
  const isGlobal = entity.session_id === null;

  return (
    <article className={`wb-entity-card ${isRejected ? "is-rejected" : ""}`}>
      <div className="wb-card-top">
        <div className="wb-card-title-group">
          <strong className="wb-entity-name">{entity.name}</strong>
          <span className="badge">{KIND_LABELS[entity.kind]}</span>
          <span className={`wb-scope-badge ${isGlobal ? "global" : "session"}`}>
            {isGlobal ? "Global" : "This tale"}
          </span>
          {isRejected && <span className="wb-status-rejected">Rejected</span>}
        </div>

        <div className="wb-card-inline-actions">
          {isRejected && (
            <button
              type="button"
              className="ghost"
              disabled={isBusy}
              onClick={() => onRestore(entity)}
            >
              Restore
            </button>
          )}
          <button
            type="button"
            className="ghost"
            disabled={isBusy}
            onClick={() => onEdit(entity)}
          >
            Edit
          </button>
          {isConfirmingDelete ? (
            <>
              <button
                type="button"
                className="button button--danger wb-danger-btn"
                disabled={isBusy}
                onClick={() => onConfirmDelete(entity.id)}
              >
                Confirm
              </button>
              <button
                type="button"
                className="ghost"
                disabled={isBusy}
                onClick={onCancelDelete}
              >
                Cancel
              </button>
            </>
          ) : (
            <button
              type="button"
              className="ghost wb-danger-ghost"
              disabled={isBusy}
              onClick={() => onRequestDelete(entity.id)}
            >
              Delete
            </button>
          )}
        </div>
      </div>

      {entity.aliases.length > 0 && (
        <div className="wb-aliases">
          <span className="meta-text">aka:</span> {entity.aliases.join(", ")}
        </div>
      )}

      {entity.notes && <p className="wb-notes">{entity.notes}</p>}
    </article>
  );
}
