import "../../styles/modules/DiaryModal.module.css";
import { DiaryEntryRow } from "./components/DiaryEntryRow";
import type { DiaryModalProps } from "./types";
import { useDiaryBrowser } from "./useDiaryBrowser";

export function DiaryModal(props: DiaryModalProps) {
  const { open, onClose } = props;
  const { copied, entries, rollCount, copyDiary } = useDiaryBrowser(props);

  if (!open) return null;

  return (
    <div className="modal-backdrop" onClick={onClose}>
      <div
        className="modal panel diary"
        role="dialog"
        aria-modal="true"
        aria-label="Game Diary"
        onClick={(event) => event.stopPropagation()}
      >
        <header className="modal-header">
          <span className="modal-icon" aria-hidden="true">
            📖
          </span>
          <h2>Game Diary</h2>
          <span className="diary-stats meta-count">
            {entries.length} entries · {rollCount} rolls
          </span>
          <button
            type="button"
            className="ghost"
            onClick={() => void copyDiary()}
          >
            {copied ? "Copied!" : "Copy"}
          </button>
          <button
            type="button"
            className="ghost modal-close"
            onClick={onClose}
            aria-label="Close"
          >
            ✕
          </button>
        </header>

        <div className="diary-scroll scroll-area">
          {entries.length === 0 ? (
            <p className="empty-state">
              The diary is blank — the tale has not yet begun.
            </p>
          ) : (
            entries.map((entry) => (
              <DiaryEntryRow key={entry.id} entry={entry} />
            ))
          )}
        </div>
      </div>
    </div>
  );
}
