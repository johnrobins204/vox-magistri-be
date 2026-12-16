import type { TurnCommitResultResponse } from "../../../shared/lib/api";

export function CommittedTurnSection({
  commitResult,
  narrationUnavailable,
  onRetryNarration,
}: {
  commitResult: TurnCommitResultResponse;
  narrationUnavailable: boolean;
  onRetryNarration?: () => void;
}) {
  return (
    <section
      className="committed-turn-result"
      aria-label="Latest committed turn"
    >
      {commitResult.status === "display_failed" ? (
        <div className="display-failure" role="status">
          <strong>The turn is committed, but its display is unavailable.</strong>
          <span>
            {commitResult.display_error ??
              "The narration could not be displayed."}
          </span>
        </div>
      ) : (
        <strong className="committed-turn-receipt">
          The turn is committed.
        </strong>
      )}
      {(commitResult.status === "display_failed" || narrationUnavailable) &&
      onRetryNarration ? (
        <button
          type="button"
          className="button retry-narration"
          onClick={onRetryNarration}
        >
          Retry narration
        </button>
      ) : null}
      {Array.isArray(commitResult.action_evidence) &&
      commitResult.action_evidence.length > 0 ? (
        <details className="action-evidence">
          <summary>Action evidence</summary>
          <pre>{JSON.stringify(commitResult.action_evidence, null, 2)}</pre>
        </details>
      ) : null}
    </section>
  );
}
