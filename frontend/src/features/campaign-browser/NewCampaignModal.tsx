import "../../styles/modules/NewCampaignModal.module.css";
import {
  CAMPAIGN_PROMPT_MAX,
  CAMPAIGN_SELECTION_MAX,
} from "./campaignBrowserLogic";
import type { NewCampaignModalProps } from "./types";
import { useNewCampaignModal } from "./useNewCampaignModal";

export function NewCampaignModal(props: NewCampaignModalProps) {
  const { open, character } = props;
  const modal = useNewCampaignModal(props);

  if (!open) return null;

  return (
    <div className="modal-backdrop" onClick={modal.closeModal}>
      <div
        className="modal panel new-campaign"
        role="dialog"
        aria-modal="true"
        aria-label="New Campaign"
        onClick={(event) => event.stopPropagation()}
      >
        <header className="modal-header">
          <span className="modal-icon" aria-hidden="true">
            ✦
          </span>
          <h2>New Campaign</h2>
          <button
            type="button"
            className="ghost modal-close"
            onClick={modal.closeModal}
            aria-label="Close"
          >
            ✕
          </button>
        </header>

        {character && (
          <p className="new-campaign-character" aria-label="Current character">
            <strong>{character.identity.name}</strong>
            {" · "}
            {modal.characterSummary}
          </p>
        )}

        <form className="new-campaign-form" onSubmit={modal.handleStart}>
          <label htmlFor="campaign-prompt">Campaign prompt</label>
          <textarea
            className="new-campaign-prompt"
            id="campaign-prompt"
            aria-label="Campaign prompt"
            value={modal.prompt}
            maxLength={CAMPAIGN_PROMPT_MAX}
            disabled={modal.locked}
            onChange={(event) => {
              modal.setPrompt(event.target.value);
              if (modal.error) modal.setError("");
            }}
            placeholder="Describe the adventure you want to begin"
          />

          <button
            type="button"
            className="ghost new-campaign-generate"
            aria-label="Generate prompt"
            disabled={modal.locked || modal.generating || modal.starting}
            onClick={() => void modal.handleGenerate()}
          >
            {modal.generating ? "Generating…" : "Generate prompt"}
          </button>

          <fieldset
            className="new-campaign-entities"
            disabled={modal.locked}
          >
            <legend>World entities</legend>
            {modal.canonEntities.length === 0 ? (
              <p className="new-campaign-empty">No canon entities yet.</p>
            ) : (
              modal.canonEntities.map((entity) => {
                const checked = modal.selectedIds.includes(entity.id);
                const uncheckedLimitReached =
                  !checked &&
                  modal.selectedIds.length >= CAMPAIGN_SELECTION_MAX;
                return (
                  <label key={entity.id} className="new-campaign-entity">
                    <input
                      type="checkbox"
                      checked={checked}
                      disabled={modal.locked || uncheckedLimitReached}
                      onChange={() => modal.toggleEntity(entity.id)}
                    />
                    <span>{entity.name}</span>
                    <small>{entity.kind}</small>
                  </label>
                );
              })
            )}
          </fieldset>

          {modal.status && (
            <div
              className="new-campaign-status"
              role="status"
              aria-live="polite"
            >
              {modal.status}
            </div>
          )}
          {modal.error && (
            <div className="new-campaign-error" role="alert">
              {modal.error}
            </div>
          )}

          <div className="new-campaign-actions">
            <button type="button" className="ghost" onClick={modal.closeModal}>
              Cancel
            </button>
            <button
              type="submit"
              className="button"
              disabled={modal.starting || modal.generating}
            >
              {modal.starting
                ? modal.locked
                  ? "Retrying…"
                  : "Starting…"
                : modal.locked
                  ? "Retry opening"
                  : "Start Campaign"}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}
