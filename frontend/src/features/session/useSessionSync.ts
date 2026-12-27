// hooks/useSessionSync.ts
import {
  useCallback,
  useEffect,
  useRef,
  useState,
  type MutableRefObject,
} from "react";
import {
  createSession,
  getIntelStatus,
  getWorldEntities,
  listMessages,
  updateMessage,
} from "../../shared/lib/api";
import { isCanon } from "../../shared/lib/corrections";
import { sendableHero } from "../../shared/lib/roster";
import type { Character } from "../../shared/lib/character";
import type { Message, WorldEntity, WsEvent } from "../../types";
import { sortEntriesByNewest, useSessionSocket } from "./useSessionSocket";

export interface UseSessionSyncParams {
  sessionStorageKey: string;
  draft: string;
  setDraft: (value: string) => void;
  setErrorText: (value: string) => void;
  composerMode: "chat" | "turn";
  bootstrapHeroRef: MutableRefObject<{
    roster: Character[];
    activeCharacterId: string | null;
  }>;
  onSessionChanged?: (sessionId: string) => void;
}

async function resolveSession(
  storageKey: string,
  heroRef: UseSessionSyncParams["bootstrapHeroRef"],
): Promise<{ id: string; created: boolean }> {
  const storedId = localStorage.getItem(storageKey);
  if (storedId) {
    try {
      await listMessages(storedId);
      return { id: storedId, created: false };
    } catch {
      localStorage.removeItem(storageKey);
    }
  }
  const hero = sendableHero(
    heroRef.current.roster,
    heroRef.current.activeCharacterId,
  );
  const session = await createSession(hero);
  return { id: session.session_id, created: true };
}

export function useSessionSync({
  sessionStorageKey,
  draft,
  setDraft,
  setErrorText,
  composerMode,
  bootstrapHeroRef,
  onSessionChanged,
}: UseSessionSyncParams) {
  const [sessionId, setSessionId] = useState<string>("");
  const [entities, setEntities] = useState<WorldEntity[]>([]);
  const [modelLoaded, setModelLoaded] = useState<boolean>(false);
  const [intelQueuePosition, setIntelQueuePosition] = useState<number | null>(
    null,
  );
  const [intelEta, setIntelEta] = useState<number | null>(null);
  const [isSending, setIsSending] = useState<boolean>(false);
  const [activeMessageId, setActiveMessageId] = useState<string | null>(null);
  const [narrationUnavailable, setNarrationUnavailable] = useState(false);

  const narrationRequestedRef = useRef<Set<string>>(new Set());
  const narrationIdentityRef = useRef<string | null>(null);
  const narrationClientIdRef = useRef<string | null>(null);
  const narrationServerIdRef = useRef<string | null>(null);

  const loadEntitiesForSession = useCallback(
    async (targetSessionId: string) => {
      try {
        const result = await getWorldEntities(targetSessionId);
        setEntities(result.entities);
      } catch {
        // Entity marks are decoration; keep current list on failure.
      }
    },
    [],
  );

  const failNarration = useCallback(() => {
    setNarrationUnavailable(true);
    narrationClientIdRef.current = null;
    narrationServerIdRef.current = null;
  }, []);

  const handleNarrationError = useCallback(
    (messageId?: string | null) => {
      if (!narrationClientIdRef.current) return;
      if (messageId && narrationServerIdRef.current !== messageId) return;
      failNarration();
    },
    [failNarration],
  );

  const handleSocketEvent = useCallback(
    (event: WsEvent) => {
      if (event.type === "entry" && event.entry.role === "user") {
        setActiveMessageId(event.entry.id);
        if (
          narrationClientIdRef.current === event.entry.client_message_id
        ) {
          narrationServerIdRef.current = event.entry.id;
        }
      } else if (event.type === "error") {
        setErrorText(event.message);
        setIsSending(false);
        handleNarrationError(event.message_id);
      } else if (event.type === "cancelled") {
        setIsSending(false);
        if (narrationServerIdRef.current === event.message_id) failNarration();
      }
    },
    [failNarration, handleNarrationError, setErrorText],
  );

  const handleSocketTurnDone = useCallback(
    (doneEvent: { message_id: string; reply_id?: string }) => {
      setIsSending(false);
      if (sessionId) void loadEntitiesForSession(sessionId);
      if (narrationServerIdRef.current === doneEvent.message_id) {
        narrationClientIdRef.current = null;
        narrationServerIdRef.current = null;
        setNarrationUnavailable(false);
      }
    },
    [loadEntitiesForSession, sessionId],
  );

  const handleSocketClose = useCallback(() => {
    setIsSending(false);
    if (narrationClientIdRef.current) setNarrationUnavailable(true);
  }, []);

  const handleSocketError = useCallback(
    (message: string) => {
      setErrorText(message);
      setIsSending(false);
      if (narrationClientIdRef.current) setNarrationUnavailable(true);
    },
    [setErrorText],
  );

  const socket = useSessionSocket({
    sessionId: sessionId || null,
    onEvent: handleSocketEvent,
    onTurnDone: handleSocketTurnDone,
    onClose: handleSocketClose,
    onError: handleSocketError,
  });

  // Bootstrap: intel status, then restore stored session or create a new one.
  useEffect(() => {
    let mounted = true;
    const start = async () => {
      try {
        const intel = await getIntelStatus();
        if (!mounted) return;
        setModelLoaded(intel.model_loaded);
        setIntelQueuePosition(intel.queue_position);
        setIntelEta(intel.estimated_wait_seconds);

        const session = await resolveSession(
          sessionStorageKey,
          bootstrapHeroRef,
        );
        if (!mounted) return;
        if (session.created) {
          localStorage.setItem(sessionStorageKey, session.id);
        }
        setSessionId(session.id);
      } catch (error) {
        if (!mounted) return;
        setErrorText(
          error instanceof Error
            ? error.message
            : "Failed to reach the backend",
        );
      }
    };
    void start();
    return () => {
      mounted = false;
    };
  }, [bootstrapHeroRef, sessionStorageKey, setErrorText]);

  // Load history & entities whenever sessionId changes.
  useEffect(() => {
    if (!sessionId) return;
    let mounted = true;
    setEntities([]);
    onSessionChanged?.(sessionId);

    const load = async () => {
      try {
        const messageList = await listMessages(sessionId);
        if (!mounted) return;
        socket.setEntries(sortEntriesByNewest(messageList.messages));
      } catch (error) {
        if (!mounted) return;
        setErrorText(
          error instanceof Error ? error.message : "Failed to load messages",
        );
      }
    };

    void load();
    void loadEntitiesForSession(sessionId);
    return () => {
      mounted = false;
    };
  }, [
    sessionId,
    loadEntitiesForSession,
    onSessionChanged,
    setErrorText,
    socket.setEntries,
  ]);

  const resetNarrationState = useCallback(() => {
    setNarrationUnavailable(false);
    narrationRequestedRef.current = new Set();
    narrationIdentityRef.current = null;
    narrationClientIdRef.current = null;
    narrationServerIdRef.current = null;
  }, []);

  const enqueueNarration = useCallback(
    (identity: string, allowRetry = false) => {
      narrationIdentityRef.current = identity;
      if (!allowRetry && narrationRequestedRef.current.has(identity)) return;
      if (socket.connectionState !== "open") {
        setNarrationUnavailable(true);
        return;
      }
      const clientMessageId = crypto.randomUUID();
      const sent = socket.sendUserMessage(
        "/narrate last-turn",
        clientMessageId,
        false,
      );
      if (!sent) {
        setNarrationUnavailable(true);
        setErrorText("Failed to request narration");
        return;
      }
      narrationClientIdRef.current = clientMessageId;
      narrationServerIdRef.current = null;
      narrationRequestedRef.current.add(identity);
      setNarrationUnavailable(false);
      setIsSending(true);
    },
    [setErrorText, socket],
  );

  const retryNarration = useCallback(() => {
    const identity = narrationIdentityRef.current;
    if (!identity) return;
    enqueueNarration(identity, true);
  }, [enqueueNarration]);

  const submitNormalChat = useCallback(() => {
    if (
      composerMode !== "chat" ||
      !sessionId ||
      socket.connectionState !== "open" ||
      isSending ||
      draft.trim().length === 0
    )
      return;
    const clientMessageId = crypto.randomUUID();
    const sent = socket.sendUserMessage(draft, clientMessageId, false);
    if (!sent) {
      setErrorText("Failed to send message");
      return;
    }
    setIsSending(true);
    setDraft("");
    setErrorText("");
  }, [
    composerMode,
    draft,
    isSending,
    sessionId,
    setDraft,
    setErrorText,
    socket,
  ]);

  const changeMessage = useCallback(
    async (
      message: Message,
      changes: { content?: string; canon?: boolean },
    ) => {
      if (!sessionId) return;
      try {
        const updated = await updateMessage(sessionId, message.id, changes);
        socket.upsertOptimisticEntry(updated);
      } catch (error) {
        setErrorText(
          error instanceof Error
            ? error.message
            : "Failed to update the message",
        );
      }
    },
    [sessionId, setErrorText, socket],
  );

  const toggleCanon = useCallback(
    (message: Message) => changeMessage(message, { canon: !isCanon(message) }),
    [changeMessage],
  );

  const editMessage = useCallback(
    (message: Message, text: string) =>
      changeMessage(message, { content: text }),
    [changeMessage],
  );

  const regenerate = useCallback(
    (message: Message) => {
      if (socket.connectionState !== "open") return;
      if (!socket.sendRegenerate(message.id)) return;
      setErrorText("");
      setIsSending(true);
    },
    [setErrorText, socket],
  );

  const askStatus = useCallback(() => {
    if (socket.connectionState === "open") {
      socket.sendStatus();
    }
    void getIntelStatus()
      .then((intel) => {
        setModelLoaded(intel.model_loaded);
        setIntelQueuePosition(intel.queue_position);
        setIntelEta(intel.estimated_wait_seconds);
      })
      .catch(() => undefined);
  }, [socket]);

  const cancelActive = useCallback(() => {
    if (activeMessageId && socket.connectionState === "open") {
      socket.sendCancel(activeMessageId);
    }
  }, [activeMessageId, socket]);

  const socketStatus: "connecting" | "open" | "closed" =
    socket.connectionState === "open"
      ? "open"
      : socket.connectionState === "connecting"
        ? "connecting"
        : "closed";

  return {
    sessionId,
    setSessionId,
    socket,
    socketStatus,
    entities,
    setEntities,
    modelLoaded,
    queuePosition: socket.queueStatus.queuePosition ?? intelQueuePosition,
    eta: socket.queueStatus.estimatedWaitSeconds ?? intelEta,
    isSending,
    narrationUnavailable,
    enqueueNarration,
    retryNarration,
    resetNarrationState,
    submitNormalChat,
    toggleCanon,
    editMessage,
    regenerate,
    askStatus,
    cancelActive,
  };
}
