import type { DiaryEntryRowProps } from "../types";

export function DiaryEntryRow({ entry }: DiaryEntryRowProps) {
  return (
    <section
      className={`diary-entry ${entry.speaker === "You" ? "player" : "dm"}`}
    >
      <header className="diary-entry-header">
        <strong className="diary-entry-speaker">{entry.speaker}</strong>
        <time className="diary-entry-timestamp">{entry.time}</time>
      </header>
      <p className="diary-entry-body">{entry.text}</p>
    </section>
  );
}
