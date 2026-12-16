import { useEffect, useRef, useState } from "react";
import { canCorrect, isCanon, isEdited } from "../../../shared/lib/corrections";
import {
  prepareManualWorldPin,
  type ManualWorldPinResult,
} from "../../../shared/lib/manualWorldPin";
import { segmentText } from "../../../shared/lib/mentions";
import { CanonToggle } from "../../admin-card/AdminCard";
import { toClock } from "../sessionLogic";
import type { NarrativeBubbleProps, PinStatus } from "../types";

export function NarrativeBubble({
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
}: NarrativeBubbleProps) {
  const isDm = message.role === "assistant";
  const correctable = canCorrect(message);
  const [editing, setEditing] = useState(false);
  const [editText, setEditText] = useState("");
  const [pinResult, setPinResult] = useState<ManualWorldPinResult | null>(null);
  const [pinPosition, setPinPosition] = useState<{
    top: number;
    left: number;
  } | null>(null);
  const [pinStatus, setPinStatus] = useState<PinStatus>("idle");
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
