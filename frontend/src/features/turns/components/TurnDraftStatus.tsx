import type { TurnDraftStatusProps } from "../types";

export function TurnDraftStatus({
  draftSaving,
  saveError,
  validation,
  onRetrySave,
}: TurnDraftStatusProps) {
  const messages = validation?.errors ?? [];

  if (!draftSaving && !saveError && messages.length === 0) {
    return null;
  }

  return (
    <div className="turn-draft-status" role="status" aria-live="polite">
      {draftSaving ? <span className="turn-saving">Saving draft…</span> : null}
      {saveError ? (
        <span className="turn-save-error">
          Draft out of sync.{" "}
          <button type="button" onClick={onRetrySave}>
            Retry save
          </button>
        </span>
      ) : null}
      {messages.length > 0 ? (
        <ul className="turn-validation-errors">
          {messages.map((msg, idx) => (
            <li key={`${idx}-${msg}`}>{msg}</li>
          ))}
        </ul>
      ) : null}
    </div>
  );
}
