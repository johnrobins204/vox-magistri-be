import { useState } from "react";
import { isCanon } from "../../shared/lib/corrections";
import "../../styles/modules/ReceiptDiagnostic.module.css";
import { buildAdminCardViewModel } from "./adminCardLogic";
import { CanonToggle } from "./components/CanonToggle";
import { ReceiptSummary } from "./components/ReceiptSummary";
import type { AdminCardProps } from "./types";

// src/features/admin-card/AdminCard.tsx
export { CanonToggle } from "./components/CanonToggle";

/** One collapsible card per admin command: header = command, body = reply (ADR-0015). */
export function AdminCard({
  command,
  reply,
  onToggleCanon,
  commitResult = null,
}: AdminCardProps) {
  const [collapsed, setCollapsed] = useState(false);
  const view = buildAdminCardViewModel(command, reply, commitResult);
  if (!view) return null;

  return (
    <article
      className={`admin-card${isCanon(view.primary) ? "" : " non-canon"}`}
    >
      <header>
        <button
          type="button"
          className="ghost admin-card-toggle"
          aria-expanded={!collapsed}
          onClick={() => setCollapsed((value) => !value)}
        >
          {view.title}
        </button>
        <CanonToggle message={view.primary} onToggle={onToggleCanon} />
      </header>
      {!collapsed && (
        <div className="admin-card-body">
          {view.bodyText && (
            <div className="admin-card-text">{view.bodyText}</div>
          )}
          {view.receipt && <ReceiptSummary receipt={view.receipt} />}
        </div>
      )}
    </article>
  );
}
