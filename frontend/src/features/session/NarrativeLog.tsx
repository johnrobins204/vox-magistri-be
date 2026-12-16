import { isCanon } from "../../shared/lib/corrections";
import { isAdmin } from "../../shared/lib/kind";
import { EntityCard } from "../../shared/ui/EntityCard";
import { AdminCard, CanonToggle } from "../admin-card/AdminCard";
import { CommittedTurnSection } from "./components/CommittedTurnSection";
import { NarrativeBubble } from "./components/NarrativeBubble";
import { RollCard } from "./components/RollCard";
import { hasTool, rollMeta } from "./sessionLogic";
import type { NarrativeLogProps } from "./types";
import { useNarrativeLog } from "./useNarrativeLog";

export function NarrativeLog({
  messages: all,
  entities,
  isSending,
  sessionId,
  onManualPin,
  onOpenEntityInWorldBuilder,
  onToggleCanon,
  onEdit,
  onRegenerate,
  commitResult = null,
  narrationUnavailable = false,
  onRetryNarration,
}: NarrativeLogProps) {
  const log = useNarrativeLog({
    messages: all,
    entities,
    isSending,
    commitResult,
    narrationUnavailable,
  });

  return (
    <>
      <div className="game-tabs" role="tablist" aria-label="Game Table views">
        <button
          type="button"
          role="tab"
          id="story-tab"
          aria-controls="story-panel"
          aria-selected={log.activeView === "story"}
          onClick={() => log.setActiveView("story")}
        >
          Story/Narrative Chat
        </button>
        <button
          type="button"
          role="tab"
          id="admin-tab"
          aria-controls="admin-panel"
          aria-selected={log.activeView === "admin"}
          onClick={() => log.setActiveView("admin")}
        >
          Admin Chat
        </button>
      </div>
      <div
        className="thread-log scroll-area"
        id={log.activeView === "story" ? "story-panel" : "admin-panel"}
        role="tabpanel"
        aria-label={
          log.activeView === "story" ? "Story/Narrative Chat" : "Admin Chat"
        }
        ref={log.logRef}
        onKeyDown={(event) => {
          if (event.key === "Escape" && log.activeMark) {
            log.dismissEntityCard(true);
          }
        }}
      >
        {log.hiddenCount > 0 ? (
          <button
            type="button"
            className="ghost earlier-note"
            onClick={() => log.setExpanded(true)}
          >
            ⬆ {log.hiddenCount} earlier{" "}
            {log.hiddenCount === 1 ? "entry" : "entries"} — reveal (full tale in
            the Game Diary)
          </button>
        ) : null}
        {log.expanded && log.messages.length > 0 ? (
          <button
            type="button"
            className="ghost earlier-note"
            onClick={() => log.setExpanded(false)}
          >
            ⬇ Show only recent turns
          </button>
        ) : null}
        {log.visible.length === 0 && !isSending ? (
          <p className="empty-state">
            The table is quiet. Use /narrate to describe your first move.
          </p>
        ) : (
          log.visible.map((message) => {
            if (isAdmin(message)) {
              if (message.role === "user") {
                return (
                  <AdminCard
                    key={message.id}
                    command={message}
                    reply={log.replies.get(message.id) ?? null}
                    onToggleCanon={onToggleCanon}
                    commitResult={commitResult}
                  />
                );
              }
              const commandId = message.meta?.reply_to;
              if (
                typeof commandId === "string" &&
                log.adminCommandIds.has(commandId)
              ) {
                return null;
              }
              return (
                <AdminCard
                  key={message.id}
                  command={null}
                  reply={message}
                  onToggleCanon={onToggleCanon}
                  commitResult={commitResult}
                />
              );
            }
            if (message.role === "assistant" && rollMeta(message)) {
              return (
                <RollCard
                  key={message.id}
                  message={message}
                  onToggleCanon={onToggleCanon}
                />
              );
            }
            if (
              message.role === "user" &&
              hasTool(log.replies.get(message.id))
            ) {
              return (
                <p
                  key={message.id}
                  className={`command-echo${isCanon(message) ? "" : " non-canon"}`}
                >
                  ⚄ {message.content ?? ""}{" "}
                  <CanonToggle message={message} onToggle={onToggleCanon} />
                </p>
              );
            }
            return (
              <NarrativeBubble
                key={message.id}
                message={message}
                entities={entities}
                isSending={isSending}
                sessionId={sessionId}
                onManualPin={onManualPin}
                onToggleCanon={onToggleCanon}
                onEdit={onEdit}
                onRegenerate={onRegenerate}
                activeMarkId={log.activeMark?.markId ?? null}
                openEntityMark={log.openEntityMark}
                toggleEntityMark={log.toggleEntityMark}
                cancelEntityLeave={log.cancelEntityLeave}
                scheduleEntityLeave={log.scheduleEntityLeave}
              />
            );
          })
        )}
        {isSending ? <p className="thinking">The DM is pondering…</p> : null}
        {log.activeView === "admin" && commitResult ? (
          <CommittedTurnSection
            commitResult={commitResult}
            narrationUnavailable={narrationUnavailable}
            onRetryNarration={onRetryNarration}
          />
        ) : null}
        {log.activeMark ? (
          <div
            ref={log.cardRef}
            onMouseEnter={log.cancelEntityLeave}
            onMouseLeave={log.scheduleEntityLeave}
            onFocusCapture={log.cancelEntityLeave}
            onBlur={(event) => {
              if (
                !event.currentTarget.contains(
                  event.relatedTarget as Node | null,
                )
              ) {
                log.scheduleEntityLeave();
              }
            }}
          >
            <EntityCard
              entity={log.activeMark.entity}
              labelId={`entity-card-label-${log.activeMark.markId}`}
              cardId={`entity-card-${log.activeMark.markId}`}
              position={log.cardPosition}
              onClose={() => log.dismissEntityCard(true)}
              onOpenWorldBuilder={
                log.activeMark.entity.status !== "rejected" &&
                onOpenEntityInWorldBuilder
                  ? () => {
                      log.dismissEntityCard(false);
                      onOpenEntityInWorldBuilder(log.activeMark!.entity.id);
                    }
                  : undefined
              }
            />
          </div>
        ) : null}
      </div>
    </>
  );
}
