import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import {
  createSession,
  generateCampaignPrompt,
  getIntelStatus,
  getWorldEntities,
  listMessages,
  openSession,
  updateMessage,
  startTurnDraft,
  updateTurnDraft,
  previewTurnDraft,
  cancelTurnDraft,
  restartTurnDraft,
  commitTurnDraft,
  type TurnDraft,
  type TurnDraftPlan,
  type TurnDraftPreviewResponse,
  type TurnCommitResultResponse,
  type TurnDraftValidation,
} from "./shared/lib/api";
import { openSessionSocket, type SessionSocket } from "./shared/lib/ws";
import { appendToken } from "./shared/lib/streaming";
import { isCanon } from "./shared/lib/corrections";
import { CharacterCreator } from "./features/character-builder/CharacterCreator";
import { CharacterPanel } from "./features/character-builder/CharacterPanel";
import { CharacterRosterModal } from "./features/character-builder/CharacterRosterModal";
import { Composer } from "./features/session/Composer";
import { CombatTracker } from "./features/combat/CombatTracker";
import { CampaignExplorer } from "./features/campaign-browser/CampaignExplorer";
import { DiaryModal } from "./features/diary-browser/DiaryModal";
import { FeatureModal, type FeatureKey } from "./shared/shell/FeatureModal";
import { WorldBuilderModal } from "./features/world-builder";
import { NarrativeLog } from "./features/session/NarrativeLog";
import { SceneBar } from "./shared/ui/SceneBar";
import {
  loadActiveId,
  loadRoster,
  removeCharacter,
  resolveActive,
  saveActiveId,
  saveRoster,
  sendableHero,
  upsertCharacter,
} from "./shared/lib/roster";
import type { Character } from "./shared/lib/character";
import type { MenuAction } from "./shared/shell/Menu";
import type { Message, WsEvent, WorldEntity } from "./types";
import {
  submitManualWorldPin,
  type ManualWorldPinDraft,
} from "./shared/lib/manualWorldPin";
import { AboutModal } from "./shared/shell/AboutModal";
import { NewCampaignModal } from "./features/campaign-browser/NewCampaignModal";
import type { CampaignSetup } from "./types";

const SESSION_STORAGE_KEY = "vox.session_id";

function isDraftConflict(error: unknown): boolean {
  const message = error instanceof Error ? error.message : String(error);
  return /stale_revision|draft_not_found|draft_not_active/.test(message);
}

function byNewest(messages: Message[]): Message[] {
  return [...messages].sort((a, b) => a.created_at.localeCompare(b.created_at));
}

function upsertMessage(messages: Message[], nextMessage: Message): Message[] {
  const index = messages.findIndex((entry) => entry.id === nextMessage.id);
  if (index === -1) {
    return byNewest([...messages, nextMessage]);
  }
  const clone = [...messages];
  clone[index] = nextMessage;
  return byNewest(clone);
}

function App() {
  const [sessionId, setSessionId] = useState<string>("");
  const [messages, setMessages] = useState<Message[]>([]);
  const [entities, setEntities] = useState<WorldEntity[]>([]);
  const [draft, setDraft] = useState<string>("");
  const [composerMode, setComposerMode] = useState<"chat" | "turn">("chat");
  const [turnPlan, setTurnPlan] = useState<TurnDraftPlan>({ steps: [] });
  const [socketStatus, setSocketStatus] = useState<
    "connecting" | "open" | "closed"
  >("connecting");
  const [queuePosition, setQueuePosition] = useState<number | null>(null);
  const [eta, setEta] = useState<number | null>(null);
  const [modelLoaded, setModelLoaded] = useState<boolean>(false);
  const [errorText, setErrorText] = useState<string>("");
  const [isSending, setIsSending] = useState<boolean>(false);
  const [activeFeature, setActiveFeature] = useState<FeatureKey | null>(null);
  const [worldBuilderOpen, setWorldBuilderOpen] = useState(false);
  const [focusEntityId, setFocusEntityId] = useState<string | null>(null);
  const [selectedEntityId, setSelectedEntityId] = useState<string | null>(null);
  const [diaryOpen, setDiaryOpen] = useState<boolean>(false);
  const [creatorOpen, setCreatorOpen] = useState<boolean>(false);
  const [rosterOpen, setRosterOpen] = useState<boolean>(false);
  const [roster, setRoster] = useState<Character[]>(() => loadRoster());
  const [activeCharacterId, setActiveCharacterId] = useState<string | null>(
    () => loadActiveId(),
  );
  const [turnPreview, setTurnPreview] = useState<TurnDraftPreviewResponse | null>(null);
  const [turnValidation, setTurnValidation] = useState<TurnDraftValidation | null>(null);
  const [turnLocked, setTurnLocked] = useState(false);
  const [turnInFlight, setTurnInFlight] = useState(false);
  const [draftSaving, setDraftSaving] = useState(false);
  const [saveError, setSaveError] = useState(false);
  const [commitResult, setCommitResult] = useState<TurnCommitResultResponse | null>(null);
  const [narrationUnavailable, setNarrationUnavailable] = useState(false);
  const narrationRequestedRef = useRef<Set<string>>(new Set());
  const narrationIdentityRef = useRef<string | null>(null);
  const narrationClientIdRef = useRef<string | null>(null);
  const [activeMessageId, setActiveMessageId] = useState<string | null>(null);
  const [combatRequested, setCombatRequested] = useState(false);
  const [combatActive, setCombatActive] = useState(false);
  const combatActiveRef = useRef(false);
  const socketRef = useRef<SessionSocket | null>(null);
  const manualPinInFlightRef = useRef(false);
  const turnDraftRef = useRef<TurnDraft | null>(null);
  const desiredPromptRef = useRef("");
  const desiredPlanRef = useRef<TurnDraftPlan>({ steps: [] });
  const clientPlanEditedRef = useRef(false);
  const desiredVersionRef = useRef(0);
  const saveRunRef = useRef<Promise<boolean> | null>(null);
  const saveSessionRef = useRef("");
  const turnSessionRef = useRef("");
  const actionInFlightRef = useRef(false);

  const character = resolveActive(roster, activeCharacterId);
  const bootstrapHeroRef = useRef({ roster, activeCharacterId });
  bootstrapHeroRef.current = { roster, activeCharacterId };
  const hasCharacter = sendableHero(bootstrapHeroRef.current.roster, bootstrapHeroRef.current.activeCharacterId) !== null;
  const combatVisible = combatActive || combatRequested;

  const handleCombatActive = useCallback((active: boolean) => {
    if (!active && combatActiveRef.current) {
      setCombatRequested(false);
    }
    combatActiveRef.current = active;
    setCombatActive(active);
  }, []);

  const [aboutOpen, setAboutOpen] = useState(false);
  const [newCampaignOpen, setNewCampaignOpen] = useState(false);
  const [pendingSessionId, setPendingSessionId] = useState<string | null>(null);
  const [pendingHero, setPendingHero] = useState<Character | null>(
    () => sendableHero(loadRoster(), loadActiveId()),
  );
  const campaignSwitchInFlightRef = useRef(false);
  const preservedCampaignDraftRef = useRef<string | null>(null);

  const handleManualPin = useCallback(
    async (draft: ManualWorldPinDraft): Promise<void> => {
      if (!sessionId)
        throw new Error("Create or restore a session before pinning");
      if (manualPinInFlightRef.current)
        throw new Error("A world pin is already in progress");

      manualPinInFlightRef.current = true;
      try {
        const created = await submitManualWorldPin({
          ...draft,
          session_id: sessionId,
        });
        setEntities((existing) => [created, ...existing]);
      } catch (error) {
        throw error instanceof Error
          ? error
          : new Error("Failed to pin selected text");
      } finally {
        manualPinInFlightRef.current = false;
      }
    },
    [sessionId],
  );

  const handleOpenEntityInWorldBuilder = useCallback(
    (entityId: string) => {
      const matched = entities.find((entity) => entity.id === entityId);
      if (!matched || matched.status === 'rejected') return;
      setSelectedEntityId(entityId);
      setFocusEntityId(entityId);
      setWorldBuilderOpen(true);
    },
    [entities],
  );

  const canSend = useMemo(
    () => draft.trim().length > 0 && !isSending,
    [draft, isSending],
  );

  const submitNormalChat = useCallback(() => {
    if (
      composerMode !== "chat" ||
      !sessionId ||
      socketStatus !== "open" ||
      !socketRef.current ||
      isSending ||
      draft.trim().length === 0
    ) return;
    const text = draft;
    const clientMessageId = crypto.randomUUID();
    try {
      socketRef.current.sendUserMessage(text, clientMessageId, false);
      setIsSending(true);
      setDraft("");
      setErrorText("");
    } catch (error) {
      setErrorText(error instanceof Error ? error.message : "Failed to send message");
    }
  }, [composerMode, draft, isSending, sessionId, socketStatus]);

  const adoptTurnDraft = useCallback((next: TurnDraft, replaceLocal = false) => {
    turnDraftRef.current = next;
    setTurnValidation(next.validation);
    if (replaceLocal) {
      desiredVersionRef.current += 1;
      desiredPromptRef.current = next.prompt;
      desiredPlanRef.current = next.plan;
      setDraft(next.prompt);
      setTurnPlan(next.plan);
    }
  }, []);

  const saveDraftNow = useCallback((): Promise<boolean> => {
    if (saveRunRef.current && saveSessionRef.current === sessionId) {
      return saveRunRef.current;
    }
    const operationSession = sessionId;
    const run = (async () => {
      while (true) {
        const server = turnDraftRef.current;
        if (!sessionId || !server || server.lifecycle !== "active") return true;
        const prompt = desiredPromptRef.current;
        const plan = desiredPlanRef.current;
        const version = desiredVersionRef.current;
        if (
          server.prompt === prompt &&
          JSON.stringify(server.plan) === JSON.stringify(plan)
        ) {
          return true;
        }
        setDraftSaving(true);
        setSaveError(false);
        try {
          const response = await updateTurnDraft(
            sessionId,
            server.draft_id,
            server.revision,
            prompt,
            plan,
          );
          if (turnSessionRef.current !== operationSession) return false;
          adoptTurnDraft(response.draft);
          const sameVersion = version === desiredVersionRef.current;
          if (sameVersion) {
            desiredPromptRef.current = response.draft.prompt;
            desiredPlanRef.current = response.draft.plan;
            setDraft(response.draft.prompt);
            setTurnPlan(response.draft.plan);
          } else {
            desiredPlanRef.current = {
              ...response.draft.plan,
              steps: desiredPlanRef.current.steps,
            };
          }
        } catch (error) {
          if (turnSessionRef.current !== operationSession) return false;
          setSaveError(true);
          setErrorText(
            error instanceof Error ? error.message : "Draft update failed",
          );
          return false;
        } finally {
          if (turnSessionRef.current === operationSession) setDraftSaving(false);
        }
      }
    })();
    saveRunRef.current = run;
    saveSessionRef.current = operationSession;
    void run.finally(() => {
      if (saveRunRef.current === run) saveRunRef.current = null;
    });
    return run;
  }, [adoptTurnDraft, sessionId]);


  // Bootstrap: intel status, then restore the stored session or create a new one.
  useEffect(() => {
    let mounted = true;

    const start = async () => {
      try {
        const intel = await getIntelStatus();
        if (!mounted) return;
        setModelLoaded(intel.model_loaded);
        setQueuePosition(intel.queue_position);
        setEta(intel.estimated_wait_seconds);

        const storedId = localStorage.getItem(SESSION_STORAGE_KEY);
        if (storedId) {
          try {
            await listMessages(storedId); // 404 -> fall through to a new session
            if (!mounted) return;
            setSessionId(storedId);
            return;
          } catch {
            localStorage.removeItem(SESSION_STORAGE_KEY);
          }
        }

        const session = await createSession(
          sendableHero(bootstrapHeroRef.current.roster, bootstrapHeroRef.current.activeCharacterId),
        );
        if (!mounted) return;
        localStorage.setItem(SESSION_STORAGE_KEY, session.session_id);
        setSessionId(session.session_id);
      } catch (error) {
        if (!mounted) return;
        setErrorText(
          error instanceof Error
            ? error.message
            : "Failed to reach the backend",
        );
        setSocketStatus("closed");
      }
    };

    void start();
    return () => {
      mounted = false;
    };
  }, []);

  // Connect the socket and load history whenever the session changes.
  useEffect(() => {
    if (!sessionId) return;
    let mounted = true;
    turnSessionRef.current = sessionId;
    setCombatRequested(false);
    combatActiveRef.current = false;
    setCombatActive(false);
    setSocketStatus("connecting");
    setEntities([]);

    const load = async () => {
      try {
        const messageList = await listMessages(sessionId);
        if (!mounted) return;
        setMessages(byNewest(messageList.messages));
      } catch (error) {
        if (!mounted) return;
        setErrorText(
          error instanceof Error ? error.message : "Failed to load messages",
        );
      }
    };
    // Entity marks are decoration: on failure keep the current list, no banner, no log.
    const loadEntities = async () => {
      try {
        const result = await getWorldEntities(sessionId);
        if (mounted) setEntities(result.entities);
      } catch {
        // Keep the current list; the log renders plain text for unknown names.
      }
    };
    void load();
    void loadEntities();

    const socket = openSessionSocket(sessionId, {
      onOpen: () => mounted && setSocketStatus("open"),
      onClose: () => {
        if (!mounted) return;
        setSocketStatus("closed");
        setIsSending(false);
        if (narrationIdentityRef.current) setNarrationUnavailable(true);
      },
      onError: (message) => {
        if (!mounted) return;
        setErrorText(message);
        setIsSending(false);
        if (narrationIdentityRef.current) setNarrationUnavailable(true);
      },
      onEvent: (event: WsEvent) => {
        if (!mounted) return;
        if (event.type === "snapshot") {
          setMessages(byNewest(event.entries));
        } else if (event.type === "entry") {
          setMessages((existing) => upsertMessage(existing, event.entry));
          if (event.entry.role === "user") setActiveMessageId(event.entry.id);
        } else if (event.type === "token") {
          setMessages((existing) => {
            const pendingId = `pending:${event.message_id}`;
            const pending = existing.find((entry) => entry.id === pendingId);
            const content = appendToken(
              { [event.message_id]: pending?.content ?? "" },
              event.message_id,
              event.content,
            )[event.message_id];
            const next: Message = pending
              ? { ...pending, content }
              : {
                  id: pendingId,
                  client_message_id: null,
                  role: "assistant",
                  content,
                  status: "running",
                  canon: true,
                  meta: { reply_to: event.message_id },
                  created_at: new Date().toISOString(),
                  updated_at: new Date().toISOString(),
                };
            return upsertMessage(existing, next);
          });
        } else if (event.type === "status") {
          setQueuePosition(event.queue_position);
          setEta(event.estimated_wait_seconds);
        } else if (event.type === "done") {
          setMessages((existing) => existing.filter((entry) => entry.id !== `pending:${event.message_id}`));
          // The server never pushes the user message's own status flip; apply it locally.
          setMessages((existing) =>
            existing.map((m) =>
              m.id === event.message_id ? { ...m, status: "completed" } : m,
            ),
          );
          setIsSending(false);
          void loadEntities();
          if (narrationClientIdRef.current === event.message_id) {
            narrationClientIdRef.current = null;
            setNarrationUnavailable(false);
          }
        } else if (event.type === "error") {
          setErrorText(event.message);
          if (event.message_id) {
            setMessages((existing) =>
              existing.filter(
                (entry) => entry.id !== `pending:${event.message_id}`,
              ),
            );
          }
          setIsSending(false);
          if (
            narrationIdentityRef.current &&
            (!event.message_id || narrationClientIdRef.current === event.message_id)
          ) {
            setNarrationUnavailable(true);
            narrationClientIdRef.current = null;
          }
        } else if (event.type === "cancelled") {
          setMessages((existing) =>
            existing.filter(
              (entry) => entry.id !== `pending:${event.message_id}`,
            ),
          );
          setIsSending(false);
        }
      },
    });
    socketRef.current = socket;

    return () => {
      mounted = false;
      socketRef.current = null;
      socket.close();
    };
  }, [sessionId]);

  useEffect(() => {
    turnDraftRef.current = null;
    turnSessionRef.current = sessionId;
    desiredPlanRef.current = { steps: [] };
    clientPlanEditedRef.current = false;
    desiredVersionRef.current += 1;
    setComposerMode("chat");
    if (preservedCampaignDraftRef.current !== null) {
      const preservedDraft = preservedCampaignDraftRef.current;
      preservedCampaignDraftRef.current = null;
      desiredPromptRef.current = preservedDraft;
      setDraft(preservedDraft);
    } else {
      desiredPromptRef.current = "";
      setDraft("");
    }
    setTurnPlan({ steps: [] });
    setTurnPreview(null);
    setTurnValidation(null);
    setCommitResult(null);
    setNarrationUnavailable(false);
    narrationRequestedRef.current = new Set();
    narrationIdentityRef.current = null;
    narrationClientIdRef.current = null;
    setSaveError(false);
    setErrorText("");
  }, [sessionId]);

  const enqueueNarration = useCallback((identity: string, allowRetry = false) => {
    narrationIdentityRef.current = identity;
    if (!allowRetry && narrationRequestedRef.current.has(identity)) return;
    if (
      socketStatus !== "open" ||
      !socketRef.current
    ) {
      setNarrationUnavailable(true);
      return;
    }
    const clientMessageId = crypto.randomUUID();
    try {
      socketRef.current.sendUserMessage(
        "/narrate last-turn",
        clientMessageId,
        false,
      );
      narrationClientIdRef.current = clientMessageId;
      narrationRequestedRef.current.add(identity);
      setNarrationUnavailable(false);
      setIsSending(true);
    } catch (error) {
      setNarrationUnavailable(true);
      setErrorText(error instanceof Error ? error.message : "Failed to request narration");
    }
  }, [socketStatus]);

  const retryNarration = useCallback(() => {
    const identity = narrationIdentityRef.current;
    if (!identity) return;
    enqueueNarration(identity, true);
  }, [enqueueNarration]);

  const submitDraft = useCallback(async () => {
    if (!sessionId || !turnDraftRef.current || actionInFlightRef.current) return;
    actionInFlightRef.current = true;
    setTurnLocked(true);
    setTurnInFlight(true);
    setErrorText("");
    try {
      if (!await saveDraftNow()) return;
      const current = turnDraftRef.current;
      if (!current) return;
      const response = await commitTurnDraft(
        sessionId,
        current.draft_id,
        current.revision,
      );
      if (turnSessionRef.current !== sessionId) return;
      setCommitResult(response);
      const turnIdentity = response.committed_turn?.identity;
      if (response.committed && typeof turnIdentity === "string" && turnIdentity) {
        enqueueNarration(turnIdentity);
      }
      setTurnPreview(null);
      setTurnValidation(null);
      setErrorText("");
      turnDraftRef.current = null;
      desiredVersionRef.current += 1;
      desiredPromptRef.current = "";
      desiredPlanRef.current = { steps: [] };
      clientPlanEditedRef.current = false;
      setDraft("");
      setTurnPlan({ steps: [] });
      setSaveError(false);
      setComposerMode("chat");
      setTurnLocked(false);
      try {
        const messageList = await listMessages(sessionId);
        setMessages(byNewest(messageList.messages));
      } catch {
        // The typed commit response remains the authoritative display fallback.
      }
    } catch (error) {
      if (isDraftConflict(error)) setSaveError(true);
      setErrorText(error instanceof Error ? error.message : "Turn commit failed");
    } finally {
      actionInFlightRef.current = false;
      setTurnLocked(false);
      setTurnInFlight(false);
    }
  }, [saveDraftNow, sessionId, enqueueNarration]);

  const changeComposerDraft = useCallback((value: string) => {
    if (composerMode === "turn") {
      desiredVersionRef.current += 1;
      desiredPromptRef.current = value;
      setDraft(value);
      setErrorText("");
      setSaveError(false);
      if (sessionId && turnDraftRef.current?.lifecycle === "active" && !turnLocked) {
        void saveDraftNow();
      }
      return;
    }
    desiredPromptRef.current = value;
    setDraft(value);
    setErrorText("");
  }, [composerMode, saveDraftNow, sessionId, turnLocked]);

  const changeTurnPlan = useCallback((next: TurnDraftPlan) => {
    clientPlanEditedRef.current = true;
    desiredVersionRef.current += 1;
    desiredPlanRef.current = next;
    setTurnPlan(next);
    setErrorText("");
    setSaveError(false);
    if (sessionId && turnDraftRef.current?.lifecycle === "active" && !turnLocked) {
      void saveDraftNow();
    }
  }, [saveDraftNow, sessionId, turnLocked]);

  const retryDraftSave = useCallback(async () => {
    if (!sessionId) return;
    setErrorText("");
    try {
      const saved = await saveDraftNow();
      if (saved) setSaveError(false);
    } catch (error) {
      setErrorText(error instanceof Error ? error.message : "Draft retry failed");
    }
  }, [saveDraftNow, sessionId]);

  const previewTurn = useCallback(async () => {
    if (!sessionId || !turnDraftRef.current || actionInFlightRef.current) return;
    actionInFlightRef.current = true;
    setTurnInFlight(true);
    setErrorText("");
    try {
      if (!await saveDraftNow()) return;
      const current = turnDraftRef.current;
      if (!current) return;
      const response = await previewTurnDraft(
        sessionId,
        current.draft_id,
        current.revision,
      );
      if (turnSessionRef.current !== sessionId) return;
      adoptTurnDraft(response.draft);
      desiredPlanRef.current = response.draft.plan;
      setTurnPlan(response.draft.plan);
      setTurnPreview(response);
    } catch (error) {
      if (isDraftConflict(error)) setSaveError(true);
      setErrorText(error instanceof Error ? error.message : "Preview failed");
    } finally {
      actionInFlightRef.current = false;
      setTurnInFlight(false);
    }
  }, [adoptTurnDraft, saveDraftNow, sessionId]);

  const cancelTurn = useCallback(async () => {
    if (!sessionId || !turnDraftRef.current || actionInFlightRef.current) return;
    actionInFlightRef.current = true;
    setTurnInFlight(true);
    setErrorText("");
    try {
      if (!await saveDraftNow()) return;
      const current = turnDraftRef.current;
      if (!current) return;
      const response = await cancelTurnDraft(
        sessionId,
        current.draft_id,
        current.revision,
      );
      if (turnSessionRef.current !== sessionId) return;
      adoptTurnDraft(response.draft);
      turnDraftRef.current = null;
      desiredVersionRef.current += 1;
      desiredPromptRef.current = "";
      desiredPlanRef.current = { steps: [] };
      clientPlanEditedRef.current = false;
      setDraft("");
      setTurnPlan({ steps: [] });
      setTurnPreview(null);
      setTurnValidation(null);
      setCommitResult(null);
      setSaveError(false);
      setErrorText("");
      setTurnLocked(false);
      setComposerMode("chat");
    } catch (error) {
      if (isDraftConflict(error)) setSaveError(true);
      setErrorText(error instanceof Error ? error.message : "Cancel failed");
    } finally {
      actionInFlightRef.current = false;
      setTurnInFlight(false);
    }
  }, [adoptTurnDraft, saveDraftNow, sessionId]);

  const restartTurn = useCallback(async () => {
    if (!sessionId || !turnDraftRef.current || actionInFlightRef.current) return;
    actionInFlightRef.current = true;
    setTurnInFlight(true);
    setErrorText("");
    try {
      if (!await saveDraftNow()) return;
      const current = turnDraftRef.current;
      if (!current) return;
      const response = await restartTurnDraft(
        sessionId,
        current.draft_id,
        current.revision,
      );
      if (turnSessionRef.current !== sessionId) return;
      adoptTurnDraft(response.draft, true);
      clientPlanEditedRef.current = false;
      setSaveError(false);
      setErrorText("");
      setComposerMode("turn");
      setTurnPreview(null);
      setTurnValidation(null);
      setCommitResult(null);
      setSaveError(false);
    } catch (error) {
      if (isDraftConflict(error)) setSaveError(true);
      setErrorText(error instanceof Error ? error.message : "Restart failed");
    } finally {
      actionInFlightRef.current = false;
      setTurnInFlight(false);
    }
  }, [adoptTurnDraft, saveDraftNow, sessionId]);

  const startTurn = useCallback(async () => {
    if (!sessionId || actionInFlightRef.current) return;
    actionInFlightRef.current = true;
    setTurnInFlight(true);
    setErrorText("");
    try {
      const response = clientPlanEditedRef.current
        ? await startTurnDraft(
            sessionId,
            desiredPromptRef.current,
            desiredPlanRef.current,
          )
        : await startTurnDraft(sessionId, desiredPromptRef.current);
      if (turnSessionRef.current !== sessionId) return;
      adoptTurnDraft(response.draft, true);
      clientPlanEditedRef.current = false;
      setSaveError(false);
      setErrorText("");
      setComposerMode("turn");
    } catch (error) {
      setErrorText(error instanceof Error ? error.message : "Turn start failed");
    } finally {
      actionInFlightRef.current = false;
      setTurnInFlight(false);
    }
  }, [adoptTurnDraft, sessionId]);

  const changeMessage = async (
    message: Message,
    changes: { content?: string; canon?: boolean },
  ) => {
    if (!sessionId) return;
    try {
      const updated = await updateMessage(sessionId, message.id, changes);
      setMessages((existing) => upsertMessage(existing, updated));
    } catch (error) {
      setErrorText(
        error instanceof Error ? error.message : "Failed to update the message",
      );
    }
  };

  const toggleCanon = (message: Message) =>
    changeMessage(message, { canon: !isCanon(message) });

  const editMessage = (message: Message, text: string) =>
    changeMessage(message, { content: text });

  const regenerate = (message: Message) => {
    if (!socketRef.current || socketStatus !== "open") return;
    setErrorText("");
    setIsSending(true);
    socketRef.current.sendRegenerate(message.id);
  };

  const openNewCampaign = (hero: Character | null) => {
    setPendingHero(hero);
    setNewCampaignOpen(true);
  };

  const startNewSession = (
    hero: Character | null = sendableHero(roster, activeCharacterId),
  ) => {
    openNewCampaign(hero);
  };

  const handleGenerateCampaignPrompt = async (
    brief: string,
    selectedIds: string[],
  ): Promise<string> => {
    const result = await generateCampaignPrompt({
      brief,
      selected_entity_ids: selectedIds,
    });
    return result.prompt;
  };

  const handleStartCampaign = async (setup: CampaignSetup): Promise<void> => {
    if (campaignSwitchInFlightRef.current) return;
    campaignSwitchInFlightRef.current = true;
    try {
      let nextId = pendingSessionId;
      if (!nextId) {
        const session = await createSession(pendingHero, setup);
        nextId = session.session_id;
        setPendingSessionId(nextId);
      }

      await openSession(nextId);
      const messageList = await listMessages(nextId);

      localStorage.setItem(SESSION_STORAGE_KEY, nextId);
      saveActiveId(pendingHero?.id ?? null);
      setActiveCharacterId(pendingHero?.id ?? null);
      setMessages(byNewest(messageList.messages));
      preservedCampaignDraftRef.current = draft;
      setSessionId(nextId);
      setPendingSessionId(null);
      setNewCampaignOpen(false);
    } catch (error) {
      throw error instanceof Error
        ? error
        : new Error("Failed to start campaign");
    } finally {
      campaignSwitchInFlightRef.current = false;
    }
  };

  const handleMenuAction = (action: MenuAction) => {
    if (action === "new-tale") {
      void startNewSession();
      return;
    }
    if (action === "about") {
      setAboutOpen(true);
      return;
    }
    if (action === "game-diary") {
      setDiaryOpen(true);
      return;
    }
    if (action === "character-builder") {
      setCreatorOpen(true);
      return;
    }
    if (action === "character-roster") {
      setRosterOpen(true);
      return;
    }
    if (action === "world-builder") {
      setWorldBuilderOpen(true);
      return;
    }
    setActiveFeature(action);
  };

  // ADR-0008 D3: a hero change at the table starts a new tale, after a confirm.
  const handleSaveCharacter = (next: Character) => {
    const nextRoster = upsertCharacter(roster, next);
    saveRoster(nextRoster);
    setRoster(nextRoster);
    const saved = nextRoster.find((c) => c.id === next.id) ?? next;
    if (saved.id === character.id) {
      saveActiveId(saved.id);
      setActiveCharacterId(saved.id);
      return;
    }
    if (!window.confirm(`Start a new tale with ${saved.identity.name}?`)) return;
    startNewSession(saved);
  };

  const handleSelectCharacter = (id: string) => {
    if (id === character.id) return;
    const target = roster.find((c) => c.id === id);
    if (!target || !window.confirm(`Start a new tale with ${target.identity.name}?`))
      return;
    startNewSession(target);
  };

  const handleDeleteCharacter = (id: string) => {
    const nextRoster = removeCharacter(roster, id);
    if (id !== character.id) {
      saveRoster(nextRoster);
      setRoster(nextRoster);
      return;
    }
    const question = "Start a new tale without a hero?";
    if (!window.confirm(question)) return;
    saveRoster(nextRoster);
    setRoster(nextRoster);
    startNewSession(null);
  };

  const askStatus = () => {
    if (socketStatus === "open") socketRef.current?.sendStatus();
    void getIntelStatus()
      .then((intel) => {
        setModelLoaded(intel.model_loaded);
        setQueuePosition(intel.queue_position);
        setEta(intel.estimated_wait_seconds);
      })
      .catch(() => undefined);
  };

  const cancelActive = () => {
    if (activeMessageId && socketStatus === "open") {
      socketRef.current?.sendCancel(activeMessageId);
    }
  };

  const updateCharacterFromCombat = (
    hpCurrent: number,
    conditions: string[],
  ) => {
    setRoster((current) => {
      const next = current.map((entry) =>
        entry.id === character.id
          ? {
              ...entry,
              hit_points: {
                ...entry.hit_points,
                current: hpCurrent,
              },
              conditions: [...conditions],
            }
          : entry,
      );
      saveRoster(next);
      return next;
    });
  };

  return (
    <main className="playboard">
      <SceneBar
        sessionId={sessionId}
        socketStatus={socketStatus}
        modelLoaded={modelLoaded}
        queuePosition={queuePosition}
        eta={eta}
        onMenuAction={handleMenuAction}
        onRefreshStatus={askStatus}
        onCancel={cancelActive}
      />

      <div className="board-grid">
        <section className="panel conversation-window" aria-label="Central chat">
          <section
            id="game-table"
            className="thread"
            aria-label="Game Table"
          >
            <h2 className="zone-heading">Game Table</h2>
            <NarrativeLog
              messages={messages}
              entities={entities}
              isSending={isSending}
              sessionId={sessionId}
              onManualPin={handleManualPin}
              onOpenEntityInWorldBuilder={handleOpenEntityInWorldBuilder}
              onToggleCanon={toggleCanon}
              onEdit={editMessage}
              onRegenerate={regenerate}
              commitResult={commitResult}
              narrationUnavailable={narrationUnavailable}
              onRetryNarration={retryNarration}
            />
            <Composer
              mode={composerMode}
              draft={draft}
              onDraftChange={changeComposerDraft}
              plan={turnPlan}
              onPlanChange={changeTurnPlan}
              onSubmit={submitNormalChat}
              canSend={canSend}
              inFlight={composerMode === "turn" ? turnInFlight : isSending}
              commitLocked={turnLocked}
              errorText={errorText}
              preview={turnPreview}
              validation={turnValidation}
              onPreview={previewTurn}
              onCommit={submitDraft}
              onCancel={cancelTurn}
              onRestart={restartTurn}
              onStart={startTurn}
              draftSaving={draftSaving}
              saveError={saveError}
              onRetrySave={retryDraftSave}
            />
          </section>
        </section>

        <CharacterPanel character={character} />

        <aside
          id="game-tools"
          className="panel right-rail"
          aria-label="Game Tools"
        >
          <h2>Game Tools</h2>
          <div className="game-tools-workspace">
            <div
              id="campaign-explorer-controller"
              className="campaign-explorer-controller"
              hidden={combatVisible}
            >
              <CampaignExplorer
                entities={entities}
                sessionId={sessionId}
                selectedEntityId={selectedEntityId}
                onEntitySelect={(entityId) => {
                  setSelectedEntityId(entityId);
                  if (!entityId) return;
                  setFocusEntityId(entityId);
                  setWorldBuilderOpen(true);
                }}
                onCombatOpen={() => {
                  if (!combatActive) setCombatRequested(true);
                }}
              />
            </div>
            <div className="combat-workspace" hidden={!combatVisible}>
              <nav
                className="combat-breadcrumb"
                aria-label="Workspace breadcrumb"
              >
                <span>Campaign Explorer</span>
                <span aria-hidden="true"> / </span>
                <strong>Combat</strong>
                {combatRequested && !combatActive ? (
                  <button
                    type="button"
                    className="combat-back"
                    aria-label="Back to Campaign Explorer"
                    onClick={() => setCombatRequested(false)}
                  >
                    Back to Campaign Explorer
                  </button>
                ) : null}
              </nav>
              <CombatTracker
                sessionId={sessionId}
                character={character}
                hasCharacter={hasCharacter}
                onError={setErrorText}
                onCharacterUpdate={updateCharacterFromCombat}
                onActiveChange={handleCombatActive}
              />
            </div>
          </div>
        </aside>
      </div>

      {errorText ? <p className="error-banner">{errorText}</p> : null}

      <FeatureModal
        feature={activeFeature}
        onClose={() => setActiveFeature(null)}
      />

      <DiaryModal
        open={diaryOpen}
        messages={messages}
        sessionId={sessionId}
        onClose={() => setDiaryOpen(false)}
      />
      <WorldBuilderModal
        open={worldBuilderOpen}
        sessionId={sessionId}
        entities={entities}
        focusEntityId={focusEntityId}
        onFocusCleared={() => setFocusEntityId(null)}
        onClose={() => setWorldBuilderOpen(false)}
        onEntitiesChange={setEntities}
      />
      <CharacterCreator
        open={creatorOpen}
        roster={roster}
        activeId={character.id}
        onSave={handleSaveCharacter}
        onSelect={handleSelectCharacter}
        onDelete={handleDeleteCharacter}
        onClose={() => setCreatorOpen(false)}
      />
      <CharacterRosterModal
        open={rosterOpen}
        onClose={() => setRosterOpen(false)}
      />
      <NewCampaignModal
        open={newCampaignOpen}
        character={pendingHero}
        entities={entities}
        pendingSessionId={pendingSessionId}
        onClose={() => setNewCampaignOpen(false)}
        onGenerate={handleGenerateCampaignPrompt}
        onStart={handleStartCampaign}
      />
      {aboutOpen && <AboutModal open={aboutOpen} onClose={() => setAboutOpen(false)} />}
    </main>
  );
}

export default App;
