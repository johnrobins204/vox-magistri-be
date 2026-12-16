import type { TurnActionBarProps } from "../types";

export function TurnActionBar({
  mode,
  inFlight,
  commitLocked,
  hasDraft,
  onStart,
  onPreview,
  onCommit,
  onCancel,
  onRestart,
}: TurnActionBarProps) {
  if (mode === "chat") {
    return (
      <div className="turn-action-bar">
        <button type="button" disabled={inFlight} onClick={onStart}>
          Plan Turn
        </button>
      </div>
    );
  }

  const busy = inFlight || commitLocked;

  return (
    <div className="turn-action-bar">
      <button type="button" disabled={busy} onClick={onPreview}>
        Preview
      </button>
      <button type="button" disabled={busy || !hasDraft} onClick={onCommit}>
        Commit Turn
      </button>
      <button type="button" disabled={busy} onClick={onRestart}>
        Restart
      </button>
      <button type="button" disabled={busy} onClick={onCancel}>
        Cancel
      </button>
    </div>
  );
}
