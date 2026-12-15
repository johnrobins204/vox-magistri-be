import { isCanon } from "../../../shared/lib/corrections";
import type { CanonToggleProps } from "../types";

export function CanonToggle({ message, onToggle }: CanonToggleProps) {
  const canon = isCanon(message);
  return (
    <button
      type="button"
      className="ghost canon-toggle"
      title={
        canon ? "Mark this entry as not canon" : "Mark this entry as canon"
      }
      onClick={() => onToggle(message)}
    >
      {canon ? "Canon" : "Not canon"}
    </button>
  );
}
