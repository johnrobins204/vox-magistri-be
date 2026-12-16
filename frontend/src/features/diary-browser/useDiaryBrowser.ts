import { useCallback, useEffect, useMemo, useState } from "react";
import {
  buildDiaryEntries,
  countDiaryRolls,
  formatDiaryTranscript,
} from "./diaryBrowserLogic";
import type { DiaryModalProps } from "./types";

export function useDiaryBrowser({
  open,
  messages,
  sessionId,
  onClose,
}: DiaryModalProps) {
  const [copied, setCopied] = useState(false);

  useEffect(() => {
    if (!open) return;
    const onEscape = (event: KeyboardEvent) => {
      if (event.key === "Escape") onClose();
    };
    document.addEventListener("keydown", onEscape);
    return () => document.removeEventListener("keydown", onEscape);
  }, [open, onClose]);

  const entries = useMemo(() => buildDiaryEntries(messages), [messages]);
  const rollCount = useMemo(() => countDiaryRolls(messages), [messages]);

  const copyDiary = useCallback(async () => {
    const text = formatDiaryTranscript(sessionId, entries);
    try {
      await navigator.clipboard.writeText(text);
      setCopied(true);
      setTimeout(() => setCopied(false), 1500);
    } catch {
      // Clipboard unavailable; leave the button state unchanged.
    }
  }, [sessionId, entries]);

  return {
    copied,
    entries,
    rollCount,
    copyDiary,
  };
}
