import {
  useEffect,
  useRef,
  useState,
  type FormEvent,
  type KeyboardEvent,
} from "react";
import { getTools } from "../../shared/lib/api";
import type { ToolInfo } from "../../types";
import { applyToolSelection, filterTools, slashQuery } from "./slash";

export function useComposer({
  mode,
  draft,
  onDraftChange,
  onSubmit,
}: {
  mode: "chat" | "turn";
  draft: string;
  onDraftChange: (value: string) => void;
  onSubmit?: () => void;
}) {
  const [tools, setTools] = useState<ToolInfo[] | null>(null);
  const [activeIndex, setActiveIndex] = useState(0);
  const [dismissedFor, setDismissedFor] = useState<string | null>(null);
  const toolsRequested = useRef(false);
  const textareaRef = useRef<HTMLTextAreaElement>(null);
  const caretDraft = useRef<string | null>(null);

  const query = slashQuery(draft);
  const matches = tools && query !== null ? filterTools(tools, query) : [];
  const open =
    mode === "chat" &&
    query !== null &&
    matches.length > 0 &&
    dismissedFor !== draft;

  useEffect(() => {
    if (mode !== "chat") return;
    if (query === null || tools !== null || toolsRequested.current) return;
    toolsRequested.current = true;
    getTools()
      .then(setTools)
      .catch(() => {})
      .finally(() => {
        toolsRequested.current = false;
      });
  }, [mode, query, tools]);

  useEffect(() => {
    void query;
    setActiveIndex(0);
  }, [query]);

  useEffect(() => {
    if (dismissedFor !== null && draft !== dismissedFor) setDismissedFor(null);
  }, [draft, dismissedFor]);

  useEffect(() => {
    if (caretDraft.current !== draft) return;
    const textarea = textareaRef.current;
    if (!textarea) return;
    textarea.focus();
    textarea.setSelectionRange(draft.length, draft.length);
    caretDraft.current = null;
  }, [draft]);

  const select = (tool: ToolInfo) => {
    const nextDraft = applyToolSelection(tool, draft);
    caretDraft.current = nextDraft;
    onDraftChange(nextDraft);
  };

  const handleSubmit = (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    if (mode !== "chat") return;
    onSubmit?.();
  };

  const handleKeyDown = (event: KeyboardEvent<HTMLTextAreaElement>) => {
    if (mode !== "chat" || !open) return;
    if (event.key === "ArrowDown") {
      event.preventDefault();
      setActiveIndex((i) => (i + 1) % matches.length);
      return;
    }
    if (event.key === "ArrowUp") {
      event.preventDefault();
      setActiveIndex((i) => (i - 1 + matches.length) % matches.length);
      return;
    }
    if (event.key === "Enter" && !event.shiftKey) {
      event.preventDefault();
      select(matches[activeIndex]);
      return;
    }
    if (event.key === " ") {
      event.preventDefault();
      const activeMatch = matches[activeIndex];
      if (activeMatch) select(activeMatch);
      return;
    }
    if (event.key === "Escape") {
      event.preventDefault();
      setDismissedFor(draft);
    }
  };

  return {
    textareaRef,
    matches,
    open,
    activeIndex,
    setActiveIndex,
    select,
    handleSubmit,
    handleKeyDown,
  };
}
