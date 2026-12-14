import type { WorldEntity } from "../../../types";
import { KIND_LABELS } from "../worldBuilderLogic";

interface DiscoveryCardProps {
  entity: WorldEntity;
  isBusy: boolean;
  onApprove: (entity: WorldEntity) => void;
  onApproveAndEdit: (entity: WorldEntity) => void;
  onReject: (entity: WorldEntity) => void;
}

function DiscoveryCard({
  entity,
  isBusy,
  onApprove,
  onApproveAndEdit,
  onReject,
}: DiscoveryCardProps) {
  const mentionCount = entity.evidence?.message_ids?.length ?? 1;

  return (
    <article className="discovery-card">
      <div className="wb-card-top">
        <div className="wb-card-title-group">
          <strong className="wb-entity-name">{entity.name}</strong>
          <span className="badge">{KIND_LABELS[entity.kind]}</span>
          <span className="wb-mention-count meta-text">
            {mentionCount} {mentionCount === 1 ? "mention" : "mentions"}
          </span>
        </div>
      </div>

      {entity.evidence?.snippet && (
        <blockquote className="discovery-snippet">
          “{entity.evidence.snippet}”
        </blockquote>
      )}

      <div className="wb-card-actions">
        <button
          type="button"
          disabled={isBusy}
          onClick={() => onApprove(entity)}
          className="button"
        >
          Approve
        </button>
        <button
          type="button"
          className="ghost"
          disabled={isBusy}
          onClick={() => onApproveAndEdit(entity)}
        >
          Approve &amp; Edit
        </button>
        <button
          type="button"
          className="ghost wb-danger-ghost"
          disabled={isBusy}
          onClick={() => onReject(entity)}
        >
          Reject
        </button>
      </div>
    </article>
  );
}

interface DiscoveriesTabProps {
  entities: WorldEntity[];
  busyId: string | null;
  onApprove: (entity: WorldEntity) => void;
  onApproveAndEdit: (entity: WorldEntity) => void;
  onReject: (entity: WorldEntity) => void;
}

export function DiscoveriesTab({
  entities,
  busyId,
  onApprove,
  onApproveAndEdit,
  onReject,
}: DiscoveriesTabProps) {
  return (
    <div className="wb-discoveries">
      {entities.length === 0 ? (
        <div className="wb-empty">
          <p>No unreviewed discoveries right now.</p>
          <p className="wb-empty-sub">
            As you play, proper nouns and titles mentioned by the Dungeon Master
            are automatically surfaced here for approval.
          </p>
        </div>
      ) : (
        entities.map((entity) => (
          <DiscoveryCard
            key={entity.id}
            entity={entity}
            isBusy={busyId === entity.id}
            onApprove={onApprove}
            onApproveAndEdit={onApproveAndEdit}
            onReject={onReject}
          />
        ))
      )}
    </div>
  );
}
