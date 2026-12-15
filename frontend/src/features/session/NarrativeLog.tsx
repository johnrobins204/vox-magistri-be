import { useCallback, useEffect, useLayoutEffect, useMemo, useRef, useState } from "react";
import type { Message, WorldEntity } from "../../types";
import type { TurnCommitResultResponse } from "../../shared/lib/api";
import { canCorrect, isCanon, isEdited } from "../../shared/lib/corrections";
import {
  isAdmin,
  projectTranscript,
  replyIndex,
  type TranscriptView,
} from "../../shared/lib/kind";
import { segmentText } from "../../shared/lib/mentions";
import { placeEntityCard } from "../../shared/lib/entityCard";
import { AdminCard, CanonToggle } from "../admin-card/AdminCard";
import { EntityCard } from "../../shared/ui/EntityCard";
import {
  prepareManualWorldPin,
  type ManualWorldPinDraft,
  type ManualWorldPinResult,
} from "../../shared/lib/manualWorldPin";

interface NarrativeLogProps {
  messages: Message[];
  entities: WorldEntity[];
  isSending: boolean;
  narrativeOnly?: boolean;
  sessionId?: string;
  onManualPin?: (draft: ManualWorldPinDraft) => Promise<void>;
  onOpenEntityInWorldBuilder?: (entityId: string) => void;
  onToggleCanon: (message: Message) => void;
  onEdit: (message: Message, text: string) => void;
  onRegenerate: (message: Message) => void;
  commitResult?: TurnCommitResultResponse | null;
  narrationUnavailable?: boolean;
  onRetryNarration?: () => void;
}

// Only the most recent turns render on screen; the full chronicle lives in
// state (and the Game Diary). A "turn" is a player action plus everything the
// table produced in response (DM narration, roll results).
const VISIBLE_TURNS = 6;

function toClock(value: string): string {
  const date = new Date(value);
  if (Number.isNaN(date.valueOf())) {
    return value;
  }
  return date.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" });
}

function rollMeta(
  message: Message,
): { expression: string; total: number } | null {
  const meta = message.meta as {
    tool?: string;
    expression?: string;
    total?: number;
  } | null;
  if (meta && meta.tool === "roll" && typeof meta.total === "number") {
    return { expression: meta.expression ?? "", total: meta.total };
  }
  return null;
}

function hasTool(message: Message | undefined): boolean {
  return typeof message?.meta?.tool === "string";
}

function RollCard({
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

interface BubbleProps {
  message: Message;
  entities: WorldEntity[];
  isSending: boolean;
  sessionId?: string;
  onManualPin?: (draft: ManualWorldPinDraft) => Promise<void>;
  onToggleCanon: (message: Message) => void;
  onEdit: (message: Message, text: string) => void;
  onRegenerate: (message: Message) => void;
  activeMarkId: string | null;
  openEntityMark: (
    entity: WorldEntity,
    trigger: HTMLElement,
    markId: string,
  ) => void;
  toggleEntityMark: (
    entity: WorldEntity,
    trigger: HTMLElement,
    markId: string,
  ) => void;
  cancelEntityLeave: () => void;
  scheduleEntityLeave: () => void;
}

function Bubble({
  message,
  entities,
  isSending,
  sessionId,
  onManualPin,
  onToggleCanon,
  onEdit,
  onRegenerate,
  activeMarkId,
  openEntityMark,
  toggleEntityMark,
  cancelEntityLeave,
  scheduleEntityLeave,
}: BubbleProps) {
  const isDm = message.role === "assistant";
  const correctable = canCorrect(message);
  const [editing, setEditing] = useState(false);
  const [editText, setEditText] = useState("");
  const [pinResult, setPinResult] = useState<ManualWorldPinResult | null>(null);
  const [pinPosition, setPinPosition] = useState<{
    top: number;
    left: number;
  } | null>(null);
  const [pinStatus, setPinStatus] = useState<
    "idle" | "pending" | "success" | "error"
  >("idle");
  const [pinError, setPinError] = useState("");
  const paragraphRef = useRef<HTMLParagraphElement | null>(null);
  const trimmed = editText.trim();

  useEffect(() => {
    if (editing) {
      setPinResult(null);
      setPinPosition(null);
      return;
    }

    const updateSelection = () => {
      const selection = window.getSelection();
      const paragraph = paragraphRef.current;
      if (
        !selection ||
        selection.isCollapsed ||
        selection.rangeCount === 0 ||
        !paragraph
      ) {
        setPinResult(null);
        setPinPosition(null);
        return;
      }

      const range = selection.getRangeAt(0);
      if (!paragraph.contains(range.commonAncestorContainer)) {
        setPinResult(null);
        setPinPosition(null);
        return;
      }

      const selectedText = selection.toString();
      const markSelection = Array.from(
        paragraph.querySelectorAll<HTMLElement>(".entity-mark"),
      ).some(
        (mark) =>
          mark.contains(range.startContainer) &&
          mark.contains(range.endContainer),
      );
      if (markSelection) {
        setPinResult(null);
        setPinPosition(null);
        return;
      }
      const result = prepareManualWorldPin(
        selectedText,
        message.content ?? "",
        sessionId ?? null,
      );
      setPinResult(result);
      setPinStatus("idle");
      setPinError("");
      const rect =
        typeof range.getBoundingClientRect === "function"
          ? range.getBoundingClientRect()
          : paragraph.getBoundingClientRect();
      setPinPosition({
        top: Math.max(8, rect.top - 44),
        left: Math.max(8, rect.left + rect.width / 2),
      });
    };

    document.addEventListener("selectionchange", updateSelection);
    return () =>
      document.removeEventListener("selectionchange", updateSelection);
  }, [editing, message.content, sessionId]);

  const startEdit = () => {
    setEditText(message.content ?? "");
    setEditing(true);
  };

  const saveEdit = () => {
    if (!trimmed) return;
    onEdit(message, trimmed);
    setEditing(false);
  };

  const submitPin = async () => {
    if (
      !pinResult ||
      pinResult.kind !== "draft" ||
      !onManualPin ||
      pinStatus === "pending" ||
      pinStatus === "success"
    )
      return;
    setPinStatus("pending");
    setPinError("");
    try {
      await onManualPin(pinResult.draft);
      setPinStatus("success");
    } catch (error) {
      setPinStatus("error");
      setPinError(
        error instanceof Error ? error.message : "Failed to pin selected text",
      );
    }
  };

  return (
    <article
      className={`bubble ${isDm ? "dm" : "player"}${isCanon(message) ? "" : " non-canon"}`}
    >
      <header>
        <strong>{isDm ? "The Dungeon Master" : "You"}</strong>
        {typeof message.meta?.turn_identity === "string" ? (
          <span
            className="turn-link"
            data-turn-identity={message.meta.turn_identity}
          >
            Turn {message.meta.turn_identity}
          </span>
        ) : null}
        <span className={`status-tag ${message.status}`}>{message.status}</span>
        {isEdited(message) ? (
          <span className="edited-badge">edited</span>
        ) : null}
        <time className="meta-time">{toClock(message.created_at)}</time>
      </header>
      {editing ? (
        <div className="edit-form">
          <textarea
            aria-label="Edit this reply"
            value={editText}
            onChange={(event) => setEditText(event.target.value)}
            rows={4}
          />
          <div className="bubble-actions">
            <button
              type="button"
              className="button correction-action"
              disabled={!trimmed}
              onClick={saveEdit}
            >
              Save
            </button>
            <button
              type="button"
              className="ghost correction-action"
              onClick={() => setEditing(false)}
            >
              Cancel
            </button>
          </div>
        </div>
      ) : (
        <p ref={paragraphRef}>
          {segmentText(message.content ?? "", entities).map((seg, i) =>
            seg.entity
              ? (() => {
                  const markId = `entity-mark-${message.id}-${i}`;
                  return (
                    <span
                      key={i}
                      id={markId}
                      role="button"
                      tabIndex={0}
                      className={`entity-mark entity-mark-${seg.entity.status}`}
                      aria-controls={`entity-card-${markId}`}
                      aria-expanded={activeMarkId === markId}
                      onMouseEnter={(event) =>
                        openEntityMark(seg.entity!, event.currentTarget, markId)
                      }
                      onMouseLeave={scheduleEntityLeave}
                      onFocus={(event) =>
                        openEntityMark(seg.entity!, event.currentTarget, markId)
                      }
                      onBlur={(event) => {
                        if (
                          !event.currentTarget.parentElement?.contains(
                            event.relatedTarget as Node | null,
                          )
                        ) {
                          scheduleEntityLeave();
                        }
                      }}
                      onClick={(event) => {
                        const selection = window.getSelection();
                        if (
                          selection &&
                          !selection.isCollapsed &&
                          selection.toString().length > 0
                        )
                          return;
                        toggleEntityMark(
                          seg.entity!,
                          event.currentTarget,
                          markId,
                        );
                      }}
                      onKeyDown={(event) => {
                        if (event.key === "Enter" || event.key === " ") {
                          event.preventDefault();
                          toggleEntityMark(
                            seg.entity!,
                            event.currentTarget,
                            markId,
                          );
                        }
                      }}
                      onMouseDown={cancelEntityLeave}
                    >
                      {seg.text}
                    </span>
                  );
                })()
              : seg.text,
          )}
        </p>
      )}
      {!editing &&
      message.meta &&
      (typeof message.meta.action_result !== "undefined" ||
        typeof message.meta.raw_result !== "undefined") ? (
        <details className="action-evidence">
          <summary>Action evidence</summary>
          <pre>
            {JSON.stringify(
              typeof message.meta.raw_result !== "undefined"
                ? message.meta.raw_result
                : message.meta.action_result,
              null,
              2,
            )}
          </pre>
        </details>
      ) : null}
      {pinResult && pinPosition && !editing ? (
        <div
          className="manual-pin-toolbar"
          style={{ top: pinPosition.top, left: pinPosition.left }}
        >
          {pinResult.kind === "draft" ? (
            <>
              <button
                type="button"
                className="button"
                aria-label="Pin to world assets"
                disabled={
                  !onManualPin ||
                  pinStatus === "pending" ||
                  pinStatus === "success"
                }
                onClick={() => void submitPin()}
              >
                {pinStatus === "pending"
                  ? "Pinning…"
                  : pinStatus === "success"
                    ? "Pinned"
                    : "Pin to world assets"}
              </button>
              {pinStatus === "error" ? (
                <span role="status" aria-live="polite">
                  {pinError}
                </span>
              ) : pinStatus === "success" ? (
                <span role="status" aria-live="polite">
                  Pinned to world assets
                </span>
              ) : null}
            </>
          ) : null}
        </div>
      ) : null}
      <div className="bubble-actions">
        {correctable && !editing ? (
          <>
            <button
              type="button"
              className="ghost correction-action"
              onClick={startEdit}
            >
              Edit
            </button>
            <button
              type="button"
              className="ghost correction-action"
              disabled={isSending}
              onClick={() => onRegenerate(message)}
            >
              Regenerate
            </button>
          </>
        ) : null}
        <CanonToggle message={message} onToggle={onToggleCanon} />
      </div>
    </article>
  );
}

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
  const [activeView, setActiveView] = useState<TranscriptView>("story");
  useEffect(() => {
    if (commitResult?.status === "display_failed") setActiveView("admin");
    else if (narrationUnavailable) setActiveView("admin");
    else if (commitResult?.status === "success") setActiveView("story");
  }, [commitResult, narrationUnavailable]);

  const messages = useMemo(
    () => projectTranscript(all, activeView),
    [all, activeView],
  );
  const logRef = useRef<HTMLDivElement | null>(null);
  const cardRef = useRef<HTMLDivElement | null>(null);
  const leaveTimerRef = useRef<ReturnType<typeof setTimeout> | null>(null);
  const activeMarkRef = useRef<{
    entity: WorldEntity;
    trigger: HTMLElement;
    markId: string;
  } | null>(null);
  const [activeMark, setActiveMark] = useState<{
    entity: WorldEntity;
    trigger: HTMLElement;
    markId: string;
  } | null>(null);
  const [cardPosition, setCardPosition] = useState({ top: 8, left: 8 });
  const [expanded, setExpanded] = useState(false);
  const replies = useMemo(() => replyIndex(messages), [messages]);

  const { visible, hiddenCount } = useMemo(() => {
    if (activeView === "admin") {
      return { visible: messages, hiddenCount: 0 };
    }
    if (expanded || messages.length === 0) {
      return { visible: messages, hiddenCount: 0 };
    }
    // Walk backwards counting player turns: a user row with no tool reply (side-chat
    // included) or whose reply is a /narrate. Other tool commands never start a turn.
    let turns = 0;
    let cut = messages.length;
    for (let i = messages.length - 1; i >= 0; i--) {
      const m = messages[i];
      const reply = replies.get(m.id);
      const isTurnStart =
        m.role === "user" &&
        (!hasTool(reply) || reply?.meta?.tool === "narrate");
      if (isTurnStart) {
        turns += 1;
        if (turns > VISIBLE_TURNS) {
          cut = i + 1;
          break;
        }
        cut = i;
      }
    }
    if (turns === 0) {
      return { visible: messages, hiddenCount: 0 };
    }
    return { visible: messages.slice(cut), hiddenCount: cut };
  }, [messages, expanded, replies, activeView]);

  // Admin replies whose command is rendered in the same log are shown inside its card.
  const adminCommandIds = useMemo(
    () =>
      new Set(
        visible.filter((m) => m.role === "user" && isAdmin(m)).map((m) => m.id),
      ),
    [visible],
  );

  const cancelEntityLeave = useCallback(() => {
    if (leaveTimerRef.current) {
      clearTimeout(leaveTimerRef.current);
      leaveTimerRef.current = null;
    }
  }, []);

  const openEntityMark = (
    entity: WorldEntity,
    trigger: HTMLElement,
    markId: string,
  ) => {
    cancelEntityLeave();
    setActiveMark((current) =>
      current?.markId === markId && current.entity.id === entity.id
        ? current
        : { entity, trigger, markId },
    );
  };

  const scheduleEntityLeave = () => {
    cancelEntityLeave();
    leaveTimerRef.current = setTimeout(() => {
      const current = activeMarkRef.current;
      const focused = document.activeElement;
      if (
        current &&
        (current.trigger.contains(focused) ||
          cardRef.current?.contains(focused))
      ) {
        leaveTimerRef.current = null;
        return;
      }
      setActiveMark(null);
      leaveTimerRef.current = null;
    }, 220);
  };

  const toggleEntityMark = (
    entity: WorldEntity,
    trigger: HTMLElement,
    markId: string,
  ) => {
    cancelEntityLeave();
    setActiveMark((current) => {
      if (current?.markId === markId) return null;
      return { entity, trigger, markId };
    });
  };

  const dismissEntityCard = useCallback(
    (restoreFocus: boolean) => {
      cancelEntityLeave();
      const trigger = activeMark?.trigger ?? null;
      setActiveMark(null);
      if (restoreFocus) trigger?.focus();
    },
    [activeMark, cancelEntityLeave],
  );

  useEffect(() => {
    setActiveMark((current) => {
      if (!current) return null;
      const matching = entities.find(
        (entity) => entity.id === current.entity.id,
      );
      if (!matching || matching.status === "rejected") return null;
      if (matching === current.entity) return current;
      return { ...current, entity: matching };
    });
  }, [entities]);

  useLayoutEffect(() => {
    activeMarkRef.current = activeMark;
    if (!activeMark) return;

    const placeCard = () => {
      const triggerRect = activeMark.trigger.getBoundingClientRect();
      const cardRect = cardRef.current
        ?.querySelector<HTMLElement>(".entity-card")
        ?.getBoundingClientRect();
      setCardPosition(
        placeEntityCard(
          triggerRect,
          {
            width: cardRect?.width && cardRect.width > 0 ? cardRect.width : 240,
            height:
              cardRect?.height && cardRect.height > 0 ? cardRect.height : 180,
          },
          { width: window.innerWidth, height: window.innerHeight },
        ),
      );
    };

    placeCard();
    window.addEventListener("resize", placeCard);
    window.addEventListener("scroll", placeCard, true);
    return () => {
      window.removeEventListener("resize", placeCard);
      window.removeEventListener("scroll", placeCard, true);
    };
  }, [activeMark]);

  useEffect(() => {
    const handlePointerDown = (event: PointerEvent) => {
      const target = event.target as Node;
      if (activeMark?.trigger.contains(target)) return;
      if (cardRef.current?.contains(target)) return;
      dismissEntityCard(false);
    };

    document.addEventListener("pointerdown", handlePointerDown);
    return () => {
      document.removeEventListener("pointerdown", handlePointerDown);
    };
  }, [activeMark, dismissEntityCard]);

  useEffect(() => {
    const handleKeyDown = (event: KeyboardEvent) => {
      const current = activeMarkRef.current;
      if (event.key === "Escape" && current) {
        cancelEntityLeave();
        const trigger = current.trigger;
        activeMarkRef.current = null;
        setActiveMark(null);
        trigger.focus();
      }
    };
    document.addEventListener("keydown", handleKeyDown);
    window.addEventListener("keydown", handleKeyDown);
    return () => {
      document.removeEventListener("keydown", handleKeyDown);
      window.removeEventListener("keydown", handleKeyDown);
    };
  }, [cancelEntityLeave]);

  useEffect(() => {
    void visible;
    void isSending;
    if (typeof logRef.current?.scrollTo === "function") {
      logRef.current.scrollTo({ top: logRef.current.scrollHeight });
    }
  }, [visible, isSending]);

  return (
    <>
      <div className="game-tabs" role="tablist" aria-label="Game Table views">
        <button
          type="button"
          role="tab"
          id="story-tab"
          aria-controls="story-panel"
          aria-selected={activeView === "story"}
          onClick={() => setActiveView("story")}
        >
          Story/Narrative Chat
        </button>
        <button
          type="button"
          role="tab"
          id="admin-tab"
          aria-controls="admin-panel"
          aria-selected={activeView === "admin"}
          onClick={() => setActiveView("admin")}
        >
          Admin Chat
        </button>
      </div>
      <div
        className="thread-log scroll-area"
        id={activeView === "story" ? "story-panel" : "admin-panel"}
        role="tabpanel"
        aria-label={
          activeView === "story" ? "Story/Narrative Chat" : "Admin Chat"
        }
        ref={logRef}
        onKeyDown={(event) => {
          if (event.key === "Escape" && activeMark) {
            dismissEntityCard(true);
          }
        }}
      >
        {hiddenCount > 0 ? (
          <button
            type="button"
            className="ghost earlier-note"
            onClick={() => setExpanded(true)}
          >
            ⬆ {hiddenCount} earlier {hiddenCount === 1 ? "entry" : "entries"} —
            reveal (full tale in the Game Diary)
          </button>
        ) : null}
        {expanded && messages.length > 0 ? (
          <button
            type="button"
            className="ghost earlier-note"
            onClick={() => setExpanded(false)}
          >
            ⬇ Show only recent turns
          </button>
        ) : null}
        {visible.length === 0 && !isSending ? (
          <p className="empty-state">
            The table is quiet. Use /narrate to describe your first move.
          </p>
        ) : (
          visible.map((message) => {
            if (isAdmin(message)) {
              if (message.role === "user") {
                return (
                  <AdminCard
                    key={message.id}
                    command={message}
                    reply={replies.get(message.id) ?? null}
                    onToggleCanon={onToggleCanon}
                    commitResult={commitResult}
                  />
                );
              }
              const commandId = message.meta?.reply_to;
              if (
                typeof commandId === "string" &&
                adminCommandIds.has(commandId)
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
            if (message.role === "user" && hasTool(replies.get(message.id))) {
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
              <Bubble
                key={message.id}
                message={message}
                entities={entities}
                isSending={isSending}
                sessionId={sessionId}
                onManualPin={onManualPin}
                onToggleCanon={onToggleCanon}
                onEdit={onEdit}
                onRegenerate={onRegenerate}
                activeMarkId={activeMark?.markId ?? null}
                openEntityMark={openEntityMark}
                toggleEntityMark={toggleEntityMark}
                cancelEntityLeave={cancelEntityLeave}
                scheduleEntityLeave={scheduleEntityLeave}
              />
            );
          })
        )}
        {isSending ? <p className="thinking">The DM is pondering…</p> : null}
        {activeView === "admin" && commitResult ? (
          <section
            className="committed-turn-result"
            aria-label="Latest committed turn"
          >
            {commitResult.status === "display_failed" ? (
              <div className="display-failure" role="status">
                <strong>
                  The turn is committed, but its display is unavailable.
                </strong>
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
            {(commitResult.status === "display_failed" ||
              narrationUnavailable) &&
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
                <pre>
                  {JSON.stringify(commitResult.action_evidence, null, 2)}
                </pre>
              </details>
            ) : null}
          </section>
        ) : null}
        {activeMark ? (
          <div
            ref={cardRef}
            onMouseEnter={cancelEntityLeave}
            onMouseLeave={scheduleEntityLeave}
            onFocusCapture={cancelEntityLeave}
            onBlur={(event) => {
              if (
                !event.currentTarget.contains(
                  event.relatedTarget as Node | null,
                )
              ) {
                scheduleEntityLeave();
              }
            }}
          >
            <EntityCard
              entity={activeMark.entity}
              labelId={`entity-card-label-${activeMark.markId}`}
              cardId={`entity-card-${activeMark.markId}`}
              position={cardPosition}
              onClose={() => dismissEntityCard(true)}
              onOpenWorldBuilder={
                activeMark.entity.status !== "rejected" &&
                onOpenEntityInWorldBuilder
                  ? () => {
                      dismissEntityCard(false);
                      onOpenEntityInWorldBuilder(activeMark.entity.id);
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
