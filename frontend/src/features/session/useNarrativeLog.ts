import {
  useCallback,
  useEffect,
  useLayoutEffect,
  useMemo,
  useRef,
  useState,
} from "react";
import type { TurnCommitResultResponse } from "../../shared/lib/api";
import { placeEntityCard } from "../../shared/lib/entityCard";
import {
  isAdmin,
  projectTranscript,
  replyIndex,
  type TranscriptView,
} from "../../shared/lib/kind";
import type { Message, WorldEntity } from "../../types";
import { hasTool, VISIBLE_TURNS } from "./sessionLogic";
import type { ActiveEntityMark } from "./types";

export function useNarrativeLog({
  messages: all,
  entities,
  isSending,
  commitResult,
  narrationUnavailable,
}: {
  messages: Message[];
  entities: WorldEntity[];
  isSending: boolean;
  commitResult: TurnCommitResultResponse | null;
  narrationUnavailable: boolean;
}) {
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
  const activeMarkRef = useRef<ActiveEntityMark | null>(null);
  const [activeMark, setActiveMark] = useState<ActiveEntityMark | null>(null);
  const [cardPosition, setCardPosition] = useState({ top: 8, left: 8 });
  const [expanded, setExpanded] = useState(false);
  const replies = useMemo(() => replyIndex(messages), [messages]);

  const { visible, hiddenCount } = useMemo(() => {
    if (activeView === "admin" || expanded || messages.length === 0) {
      return { visible: messages, hiddenCount: 0 };
    }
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

  const openEntityMark = useCallback(
    (entity: WorldEntity, trigger: HTMLElement, markId: string) => {
      cancelEntityLeave();
      setActiveMark((current) =>
        current?.markId === markId && current.entity.id === entity.id
          ? current
          : { entity, trigger, markId },
      );
    },
    [cancelEntityLeave],
  );

  const scheduleEntityLeave = useCallback(() => {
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
  }, [cancelEntityLeave]);

  const toggleEntityMark = useCallback(
    (entity: WorldEntity, trigger: HTMLElement, markId: string) => {
      cancelEntityLeave();
      setActiveMark((current) => {
        if (current?.markId === markId) return null;
        return { entity, trigger, markId };
      });
    },
    [cancelEntityLeave],
  );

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

  return {
    activeView,
    setActiveView,
    messages,
    logRef,
    cardRef,
    activeMark,
    cardPosition,
    expanded,
    setExpanded,
    replies,
    visible,
    hiddenCount,
    adminCommandIds,
    cancelEntityLeave,
    openEntityMark,
    scheduleEntityLeave,
    toggleEntityMark,
    dismissEntityCard,
  };
}
