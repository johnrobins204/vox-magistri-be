import { PlanEditor } from "./components/PlanEditor";
import { SlashPicker } from "./components/SlashPicker";
import { extractPreviewData } from "./sessionLogic";
import type { ComposerProps } from "./types";
import { useComposer } from "./useComposer";

export type { ComposerProps } from "./types";

export function Composer({
  mode,
  draft,
  onDraftChange,
  onSubmit,
  onPreview,
  onCommit,
  onCancel,
  onRestart,
  onStart,
  canSend = true,
  inFlight = false,
  commitLocked = false,
  errorText,
  preview,
  plan = { steps: [] },
  onPlanChange = () => {},
  draftSaving = false,
  saveError = false,
  onRetrySave,
  validation,
}: ComposerProps) {
  const composer = useComposer({ mode, draft, onDraftChange, onSubmit });
  const { mergedValidation, guidance, sampleItems } = extractPreviewData(
    preview,
    validation,
  );

  return (
    <form className="composer panel" onSubmit={composer.handleSubmit}>
      <label htmlFor="prompt">What do you do?</label>
      {mode === "chat" && composer.open && (
        <SlashPicker
          tools={composer.matches}
          activeIndex={composer.activeIndex}
          onSelect={composer.select}
          onHover={composer.setActiveIndex}
        />
      )}
      <textarea
        ref={composer.textareaRef}
        id="prompt"
        aria-label="Prompt"
        value={draft}
        onChange={(event) => onDraftChange(event.target.value)}
        onKeyDown={composer.handleKeyDown}
        maxLength={4096}
        placeholder="Describe what you do…"
        aria-controls={composer.open ? "slash-picker" : undefined}
        aria-expanded={composer.open}
        disabled={commitLocked}
      />
      {mode === "turn" ? (
        <PlanEditor
          plan={plan}
          onChange={onPlanChange}
          disabled={commitLocked}
          validation={mergedValidation}
        />
      ) : null}
      <div className="composer-row">
        <span>{draft.length}/4096</span>
        {mode === "chat" ? (
          <>
            {onSubmit ? (
              <button
                type="submit"
                className="button"
                disabled={!canSend || inFlight}
              >
                Send
              </button>
            ) : null}
            {onStart ? (
              <button
                type="button"
                className="button"
                onClick={onStart}
                disabled={inFlight}
              >
                Start turn
              </button>
            ) : null}
          </>
        ) : (
          <>
            {draftSaving ? <span role="status">Saving draft…</span> : null}
            {saveError && onRetrySave ? (
              <button
                type="button"
                className="ghost"
                onClick={onRetrySave}
                disabled={draftSaving || inFlight}
              >
                Retry save
              </button>
            ) : null}
            {onPreview ? (
              <button
                type="button"
                className="button"
                onClick={onPreview}
                disabled={!canSend || inFlight}
              >
                Preview
              </button>
            ) : null}
            {onCommit ? (
              <button
                type="button"
                className="button"
                onClick={onCommit}
                disabled={!canSend || inFlight || commitLocked}
              >
                Commit
              </button>
            ) : null}
            {onCancel ? (
              <button
                type="button"
                className="button"
                onClick={onCancel}
                disabled={inFlight || commitLocked}
              >
                Cancel
              </button>
            ) : null}
            {onRestart ? (
              <button
                type="button"
                className="button"
                onClick={onRestart}
                disabled={inFlight}
              >
                Restart
              </button>
            ) : null}
          </>
        )}
      </div>
      {mode === "turn" && preview !== undefined ? (
        <details className="turn-preview">
          <summary>Disposable preview samples</summary>
          {guidance.length > 0 ? (
            <div className="turn-preview-guidance">
              {guidance.map((entry) => (
                <p key={entry}>{entry}</p>
              ))}
            </div>
          ) : null}
          {Array.isArray(sampleItems) && sampleItems.length > 0 ? (
            <pre>{JSON.stringify(sampleItems, null, 2)}</pre>
          ) : null}
        </details>
      ) : null}
      {errorText ? (
        <p className="composer-error" role="alert">
          {errorText}
        </p>
      ) : null}
    </form>
  );
}
