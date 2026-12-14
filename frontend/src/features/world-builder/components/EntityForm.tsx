import type React from "react";
import type { EntityKind, EntityStatus } from "../../../types";
import type { EntityFormDraft, FormState } from "../types";
import {
  KIND_OPTIONS,
  NAME_MAX,
  NOTES_HINT_THRESHOLD,
  NOTES_MAX,
} from "../worldBuilderLogic";

interface EntityFormProps {
  formState: FormState;
  draft: EntityFormDraft;
  sessionId: string | null;
  saving: boolean;
  onChangeDraft: (patch: Partial<EntityFormDraft>) => void;
  onCancel: () => void;
  onSubmit: (event: React.FormEvent) => void;
}

function getFormHeading(formState: FormState): string {
  if (formState.mode === "create") return "New Canon Entry";
  if (formState.presetStatus === "canon") {
    return `Approve & Edit: ${formState.entity.name}`;
  }
  return `Edit Entry: ${formState.entity.name}`;
}

function getSubmitLabel(formState: FormState, saving: boolean): string {
  if (saving) return "Saving…";
  if (formState.mode === "edit" && formState.presetStatus === "canon") {
    return "Approve & Save";
  }
  return "Save Entry";
}

export function EntityForm({
  formState,
  draft,
  sessionId,
  saving,
  onChangeDraft,
  onCancel,
  onSubmit,
}: EntityFormProps) {
  return (
    <form className="wb-form" onSubmit={onSubmit}>
      <div className="wb-form-header">
        <h3>{getFormHeading(formState)}</h3>
      </div>

      <div className="wb-form-row">
        <label className="form-field wb-field-grow">
          <span>Name *</span>
          <input
            type="text"
            value={draft.name}
            maxLength={NAME_MAX}
            required
            placeholder="e.g. Captain Vane, The Sunken Archive"
            onChange={(e) => onChangeDraft({ name: e.target.value })}
            autoFocus
          />
        </label>

        <label className="form-field wb-field-kind">
          <span>Kind</span>
          <select
            value={draft.kind}
            onChange={(e) =>
              onChangeDraft({ kind: e.target.value as EntityKind })
            }
          >
            {KIND_OPTIONS.map((opt) => (
              <option key={opt.value} value={opt.value}>
                {opt.label}
              </option>
            ))}
          </select>
        </label>
      </div>

      <label className="form-field">
        <span>Aliases (comma-separated, up to 20)</span>
        <input
          type="text"
          value={draft.aliases}
          placeholder="e.g. Vane, Old Ironhand"
          onChange={(e) => onChangeDraft({ aliases: e.target.value })}
        />
      </label>

      <label className="form-field">
        <div className="wb-label-row">
          <span>Lore Notes</span>
          <span className="wb-char-count meta-text">
            {draft.notes.length}/{NOTES_MAX}
          </span>
        </div>
        <textarea
          rows={4}
          value={draft.notes}
          maxLength={NOTES_MAX}
          placeholder="Key facts injected into the Dungeon Master's memory..."
          onChange={(e) => onChangeDraft({ notes: e.target.value })}
        />
        {draft.notes.length > NOTES_HINT_THRESHOLD && (
          <small className="wb-hint">
            Tip: The narrator injects up to 1,500 characters of total lore per
            turn—keep notes concise so more entities fit.
          </small>
        )}
      </label>

      {formState.mode === "create" ? (
        <div className="wb-scope-picker">
          <span className="wb-scope-label">Scope:</span>
          <button
            type="button"
            className={`wb-pill filter-pill ${!draft.isGlobal && sessionId ? "active" : ""}`}
            disabled={!sessionId}
            onClick={() => onChangeDraft({ isGlobal: false })}
          >
            This tale
          </button>
          <button
            type="button"
            className={`wb-pill filter-pill ${draft.isGlobal || !sessionId ? "active" : ""}`}
            onClick={() => onChangeDraft({ isGlobal: true })}
          >
            Global (all tales)
          </button>
        </div>
      ) : (
        <label className="form-field wb-field-kind">
          <span>Status</span>
          <select
            value={draft.status}
            onChange={(e) =>
              onChangeDraft({ status: e.target.value as EntityStatus })
            }
          >
            <option value="canon">Canon (active in DM memory)</option>
            <option value="pending">Pending (unreviewed discovery)</option>
            <option value="rejected">Rejected (ignored by miner)</option>
          </select>
        </label>
      )}

      <div className="modal-actions">
        <button
          type="button"
          className="ghost"
          disabled={saving}
          onClick={onCancel}
        >
          Cancel
        </button>
        <button type="submit" className="button" disabled={saving}>
          {getSubmitLabel(formState, saving)}
        </button>
      </div>
    </form>
  );
}
