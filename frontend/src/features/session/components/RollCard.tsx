import { isCanon } from "../../../shared/lib/corrections";
import type { Message } from "../../../types";
import { CanonToggle } from "../../admin-card/AdminCard";
import { rollMeta, toClock } from "../sessionLogic";

export function RollCard({
  message,
  onToggleCanon,
}: {
  message: Message;
  onToggleCanon: (message: Message) => void;
}) {
  const roll = rollMeta(message);
  if (!roll) return null;
  return (
    <article className={`roll-card${isCanon(message) ? "" : " non-canon"}`}>
      <div className="roll-die-face" aria-hidden="true">
        ⬢
      </div>
      <div className="roll-body">
        <span className="roll-expression">{roll.expression}</span>
        <span className="roll-total">{roll.total}</span>
        <span className="roll-detail meta-text">{message.content}</span>
      </div>
      <time className="meta-time">{toClock(message.created_at)}</time>
      <CanonToggle message={message} onToggle={onToggleCanon} />
    </article>
  );
}
