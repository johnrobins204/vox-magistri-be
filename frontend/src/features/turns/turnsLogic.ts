import { useCallback, useRef, useState } from "react";
import {
  cancelTurnDraft,
  commitTurnDraft,
  listMessages,
  previewTurnDraft,
  restartTurnDraft,
  startTurnDraft,
  type TurnCommitResultResponse,
  type TurnDraftPlan,
  type TurnDraftPreviewResponse,
  type TurnDraftValidation,
} from "../../shared/lib/api";
import { isDraftConflict, useDraftSync } from "./draftSync";
import type {
  ComposerMode,
  TurnsController,
  UseTurnsLogicParams,
} from "./types";

export function useTurnsLogic({
  sessionId,
  setDraft,
  setErrorText,
  setMessages,
  byNewest,
  enqueueNarration,
  turnSessionRef,
}: UseTurnsLogicParams): TurnsController {
  const [composerMode, setComposerMode] = useState<ComposerMode>("chat");
  const [turnPlan, setTurnPlan] = useState<TurnDraftPlan>({ steps: [] });
  const [turnPreview, setTurnPreview] =
    useState<TurnDraftPreviewResponse | null>(null);
  const [turnValidation, setTurnValidation] =
    useState<TurnDraftValidation | null>(null);
  const [turnLocked, setTurnLocked] = useState(false);
  const [turnInFlight, setTurnInFlight] = useState(false);
  const [commitResult, setCommitResult] =
    useState<TurnCommitResultResponse | null>(null);

  const actionInFlightRef = useRef(false);

  const sync = useDraftSync({
    sessionId,
    turnSessionRef,
    setDraft,
    setTurnPlan,
    setTurnValidation,
    setErrorText,
  });

  const runTurnAction = useCallback(
    async (
      fallbackError: string,
      action: (draftId: string, revision: number) => Promise<void>,
      options?: { requireDraft?: boolean; lockDuringSave?: boolean },
    ) => {
      if (!sessionId || actionInFlightRef.current) return;
      const current = sync.turnDraftRef.current;
      if (options?.requireDraft && !current) return;

      actionInFlightRef.current = true;
      if (options?.lockDuringSave) setTurnLocked(true);
      setTurnInFlight(true);
      setErrorText("");
      try {
        if (options?.requireDraft) {
          if (!(await sync.saveDraftNow())) return;
          const fresh = sync.turnDraftRef.current;
          if (!fresh) return;
          await action(fresh.draft_id, fresh.revision);
        } else {
          await action(current?.draft_id ?? "", current?.revision ?? 0);
        }
      } catch (error) {
        if (isDraftConflict(error)) sync.setSaveError(true);
        setErrorText(error instanceof Error ? error.message : fallbackError);
      } finally {
        actionInFlightRef.current = false;
        if (options?.lockDuringSave) setTurnLocked(false);
        setTurnInFlight(false);
      }
    },
    [sessionId, setErrorText, sync],
  );

  const startTurn = useCallback(
    () =>
      runTurnAction("Turn start failed", async () => {
        const response = sync.clientPlanEditedRef.current
          ? await startTurnDraft(
              sessionId,
              sync.desiredPromptRef.current,
              sync.desiredPlanRef.current,
            )
          : await startTurnDraft(sessionId, sync.desiredPromptRef.current);
        if (turnSessionRef.current !== sessionId) return;
        sync.adoptTurnDraft(response.draft, true);
        sync.clientPlanEditedRef.current = false;
        sync.setSaveError(false);
        setErrorText("");
        setComposerMode("turn");
      }),
    [runTurnAction, sessionId, setErrorText, sync, turnSessionRef],
  );

  const previewTurn = useCallback(
    () =>
      runTurnAction(
        "Preview failed",
        async (draftId, revision) => {
          const response = await previewTurnDraft(sessionId, draftId, revision);
          if (turnSessionRef.current !== sessionId) return;
          sync.adoptTurnDraft(response.draft);
          sync.desiredPlanRef.current = response.draft.plan;
          setTurnPlan(response.draft.plan);
          setTurnPreview(response);
        },
        { requireDraft: true },
      ),
    [runTurnAction, sessionId, sync, turnSessionRef],
  );

  const submitDraft = useCallback(
    () =>
      runTurnAction(
        "Turn commit failed",
        async (draftId, revision) => {
          const response = await commitTurnDraft(sessionId, draftId, revision);
          if (turnSessionRef.current !== sessionId) return;
          setCommitResult(response);
          const turnIdentity = response.committed_turn?.identity;
          if (
            response.committed &&
            typeof turnIdentity === "string" &&
            turnIdentity
          ) {
            enqueueNarration(turnIdentity);
          }
          setTurnPreview(null);
          setTurnValidation(null);
          setErrorText("");
          sync.clearDraftRefs("");
          setComposerMode("chat");
          setTurnLocked(false);
          try {
            const messageList = await listMessages(sessionId);
            setMessages(byNewest(messageList.messages));
          } catch {
            // The typed commit response remains the authoritative display fallback.
          }
        },
        { requireDraft: true, lockDuringSave: true },
      ),
    [
      byNewest,
      enqueueNarration,
      runTurnAction,
      sessionId,
      setErrorText,
      setMessages,
      sync,
      turnSessionRef,
    ],
  );

  const cancelTurn = useCallback(
    () =>
      runTurnAction(
        "Cancel failed",
        async (draftId, revision) => {
          const response = await cancelTurnDraft(sessionId, draftId, revision);
          if (turnSessionRef.current !== sessionId) return;
          sync.adoptTurnDraft(response.draft);
          sync.clearDraftRefs("");
          setTurnPreview(null);
          setTurnValidation(null);
          setCommitResult(null);
          setErrorText("");
          setTurnLocked(false);
          setComposerMode("chat");
        },
        { requireDraft: true },
      ),
    [runTurnAction, sessionId, setErrorText, sync, turnSessionRef],
  );

  const restartTurn = useCallback(
    () =>
      runTurnAction(
        "Restart failed",
        async (draftId, revision) => {
          const response = await restartTurnDraft(sessionId, draftId, revision);
          if (turnSessionRef.current !== sessionId) return;
          sync.adoptTurnDraft(response.draft, true);
          sync.clientPlanEditedRef.current = false;
          setErrorText("");
          setComposerMode("turn");
          setTurnPreview(null);
          setTurnValidation(null);
          setCommitResult(null);
        },
        { requireDraft: true },
      ),
    [runTurnAction, sessionId, setErrorText, sync, turnSessionRef],
  );

  const changeComposerDraft = useCallback(
    (value: string) => {
      if (composerMode === "turn") {
        sync.desiredVersionRef.current += 1;
        sync.desiredPromptRef.current = value;
        setDraft(value);
        setErrorText("");
        sync.setSaveError(false);
        if (
          sessionId &&
          sync.turnDraftRef.current?.lifecycle === "active" &&
          !turnLocked
        ) {
          void sync.saveDraftNow();
        }
        return;
      }
      sync.desiredPromptRef.current = value;
      setDraft(value);
      setErrorText("");
    },
    [composerMode, sessionId, setDraft, setErrorText, sync, turnLocked],
  );

  const changeTurnPlan = useCallback(
    (next: TurnDraftPlan) => {
      sync.clientPlanEditedRef.current = true;
      sync.desiredVersionRef.current += 1;
      sync.desiredPlanRef.current = next;
      setTurnPlan(next);
      setErrorText("");
      sync.setSaveError(false);
      if (
        sessionId &&
        sync.turnDraftRef.current?.lifecycle === "active" &&
        !turnLocked
      ) {
        void sync.saveDraftNow();
      }
    },
    [sessionId, setErrorText, sync, turnLocked],
  );

  const retryDraftSave = useCallback(async () => {
    if (!sessionId) return;
    setErrorText("");
    try {
      const saved = await sync.saveDraftNow();
      if (saved) sync.setSaveError(false);
    } catch (error) {
      setErrorText(
        error instanceof Error ? error.message : "Draft retry failed",
      );
    }
  }, [sessionId, setErrorText, sync]);

  const { resetDraftSync, clearDraftRefs } = sync;
  const resetForSession = useCallback(
    (nextSessionId: string, initialDraft: string) => {
      turnSessionRef.current = nextSessionId;
      resetDraftSync();
      clearDraftRefs(initialDraft);
      setComposerMode("chat");
      setTurnPreview(null);
      setTurnValidation(null);
      setCommitResult(null);
      setTurnLocked(false);
      setTurnInFlight(false);
    },
    [clearDraftRefs, resetDraftSync, turnSessionRef],
  );

  return {
    composerMode,
    turnPlan,
    turnPreview,
    turnValidation,
    turnLocked,
    turnInFlight,
    draftSaving: sync.draftSaving,
    saveError: sync.saveError,
    commitResult,
    startTurn,
    previewTurn,
    submitDraft,
    cancelTurn,
    restartTurn,
    changeComposerDraft,
    changeTurnPlan,
    retryDraftSave,
    resetForSession,
  };
}
