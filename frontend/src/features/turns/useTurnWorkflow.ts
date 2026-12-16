import { useCallback, useRef, useState } from "react";
import {
  cancelTurnDraft,
  commitTurnDraft,
  listMessages,
  previewTurnDraft,
  restartTurnDraft,
  startTurnDraft,
  updateTurnDraft,
  type TurnCommitResultResponse,
  type TurnDraft,
  type TurnDraftPlan,
  type TurnDraftPreviewResponse,
  type TurnDraftValidation,
} from "../../shared/lib/api";
import type { Message } from "../../types";

interface UseTurnWorkflowParams {
  sessionId: string;
  draft: string;
  setDraft: (value: string) => void;
  setErrorText: (value: string) => void;
  setMessages: React.Dispatch<React.SetStateAction<Message[]>>;
  byNewest: (messages: Message[]) => Message[];
  enqueueNarration: (identity: string, allowRetry?: boolean) => void;
  turnSessionRef: React.MutableRefObject<string>;
}

function isDraftConflict(error: unknown): boolean {
  const message = error instanceof Error ? error.message : String(error);
  return /stale_revision|draft_not_found|draft_not_active/.test(message);
}

export function useTurnWorkflow({
  sessionId,
  draft,
  setDraft,
  setErrorText,
  setMessages,
  byNewest,
  enqueueNarration,
  turnSessionRef,
}: UseTurnWorkflowParams) {
  const [composerMode, setComposerMode] = useState<"chat" | "turn">("chat");
  const [turnPlan, setTurnPlan] = useState<TurnDraftPlan>({ steps: [] });
  const [turnPreview, setTurnPreview] =
    useState<TurnDraftPreviewResponse | null>(null);
  const [turnValidation, setTurnValidation] =
    useState<TurnDraftValidation | null>(null);
  const [turnLocked, setTurnLocked] = useState(false);
  const [turnInFlight, setTurnInFlight] = useState(false);
  const [draftSaving, setDraftSaving] = useState(false);
  const [saveError, setSaveError] = useState(false);
  const [commitResult, setCommitResult] =
    useState<TurnCommitResultResponse | null>(null);

  const turnDraftRef = useRef<TurnDraft | null>(null);
  const desiredPromptRef = useRef("");
  const desiredPlanRef = useRef<TurnDraftPlan>({ steps: [] });
  const desiredVersionRef = useRef(0);
  const saveRunRef = useRef<Promise<boolean> | null>(null);
  const saveSessionRef = useRef("");
  const actionInFlightRef = useRef(false);
  const clientPlanEditedRef = useRef(false);

  const adoptTurnDraft = useCallback(
    (next: TurnDraft, replaceLocal = false) => {
      turnDraftRef.current = next;
      setTurnValidation(next.validation);
      if (replaceLocal) {
        desiredVersionRef.current += 1;
        desiredPromptRef.current = next.prompt;
        desiredPlanRef.current = next.plan;
        setDraft(next.prompt);
        setTurnPlan(next.plan);
      }
    },
    [setDraft],
  );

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
          if (turnSessionRef.current === operationSession)
            setDraftSaving(false);
        }
      }
    })();
    saveRunRef.current = run;
    saveSessionRef.current = operationSession;
    void run.finally(() => {
      if (saveRunRef.current === run) saveRunRef.current = null;
    });
    return run;
  }, [adoptTurnDraft, sessionId, setDraft, setErrorText, turnSessionRef]);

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
      setErrorText(
        error instanceof Error ? error.message : "Turn start failed",
      );
    } finally {
      actionInFlightRef.current = false;
      setTurnInFlight(false);
    }
  }, [adoptTurnDraft, sessionId, setErrorText, turnSessionRef]);

  const previewTurn = useCallback(async () => {
    if (!sessionId || !turnDraftRef.current || actionInFlightRef.current)
      return;
    actionInFlightRef.current = true;
    setTurnInFlight(true);
    setErrorText("");
    try {
      if (!(await saveDraftNow())) return;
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
  }, [adoptTurnDraft, saveDraftNow, sessionId, setErrorText, turnSessionRef]);

  const submitDraft = useCallback(async () => {
    if (!sessionId || !turnDraftRef.current || actionInFlightRef.current)
      return;
    actionInFlightRef.current = true;
    setTurnLocked(true);
    setTurnInFlight(true);
    setErrorText("");
    try {
      if (!(await saveDraftNow())) return;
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
      setErrorText(
        error instanceof Error ? error.message : "Turn commit failed",
      );
    } finally {
      actionInFlightRef.current = false;
      setTurnLocked(false);
      setTurnInFlight(false);
    }
  }, [
    byNewest,
    enqueueNarration,
    saveDraftNow,
    sessionId,
    setDraft,
    setErrorText,
    setMessages,
    turnSessionRef,
  ]);

  const cancelTurn = useCallback(async () => {
    if (!sessionId || !turnDraftRef.current || actionInFlightRef.current)
      return;
    actionInFlightRef.current = true;
    setTurnInFlight(true);
    setErrorText("");
    try {
      if (!(await saveDraftNow())) return;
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
  }, [
    adoptTurnDraft,
    saveDraftNow,
    sessionId,
    setDraft,
    setErrorText,
    turnSessionRef,
  ]);

  const restartTurn = useCallback(async () => {
    if (!sessionId || !turnDraftRef.current || actionInFlightRef.current)
      return;
    actionInFlightRef.current = true;
    setTurnInFlight(true);
    setErrorText("");
    try {
      if (!(await saveDraftNow())) return;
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
    } catch (error) {
      if (isDraftConflict(error)) setSaveError(true);
      setErrorText(error instanceof Error ? error.message : "Restart failed");
    } finally {
      actionInFlightRef.current = false;
      setTurnInFlight(false);
    }
  }, [adoptTurnDraft, saveDraftNow, sessionId, setErrorText, turnSessionRef]);

  const changeComposerDraft = useCallback(
    (value: string) => {
      if (composerMode === "turn") {
        desiredVersionRef.current += 1;
        desiredPromptRef.current = value;
        setDraft(value);
        setErrorText("");
        setSaveError(false);
        if (
          sessionId &&
          turnDraftRef.current?.lifecycle === "active" &&
          !turnLocked
        ) {
          void saveDraftNow();
        }
        return;
      }
      desiredPromptRef.current = value;
      setDraft(value);
      setErrorText("");
    },
    [composerMode, saveDraftNow, sessionId, setDraft, setErrorText, turnLocked],
  );

  const changeTurnPlan = useCallback(
    (next: TurnDraftPlan) => {
      clientPlanEditedRef.current = true;
      desiredVersionRef.current += 1;
      desiredPlanRef.current = next;
      setTurnPlan(next);
      setErrorText("");
      setSaveError(false);
      if (
        sessionId &&
        turnDraftRef.current?.lifecycle === "active" &&
        !turnLocked
      ) {
        void saveDraftNow();
      }
    },
    [saveDraftNow, sessionId, setErrorText, turnLocked],
  );

  const retryDraftSave = useCallback(async () => {
    if (!sessionId) return;
    setErrorText("");
    try {
      const saved = await saveDraftNow();
      if (saved) setSaveError(false);
    } catch (error) {
      setErrorText(
        error instanceof Error ? error.message : "Draft retry failed",
      );
    }
  }, [saveDraftNow, sessionId, setErrorText]);

  const syncDraftText = useCallback(
    (value: string) => {
      desiredPromptRef.current = value;
      setDraft(value);
    },
    [setDraft],
  );

  const resetForSession = useCallback(
    (nextSessionId: string, initialDraft: string) => {
      turnDraftRef.current = null;
      turnSessionRef.current = nextSessionId;
      desiredPlanRef.current = { steps: [] };
      clientPlanEditedRef.current = false;
      desiredVersionRef.current += 1;
      desiredPromptRef.current = initialDraft;
      setComposerMode("chat");
      setDraft(initialDraft);
      setTurnPlan({ steps: [] });
      setTurnPreview(null);
      setTurnValidation(null);
      setCommitResult(null);
      setTurnLocked(false);
      setTurnInFlight(false);
      setDraftSaving(false);
      setSaveError(false);
    },
    [setDraft, turnSessionRef],
  );

  return {
    composerMode,
    turnPlan,
    turnPreview,
    turnValidation,
    turnLocked,
    turnInFlight,
    draftSaving,
    saveError,
    commitResult,
    draft,
    startTurn,
    previewTurn,
    submitDraft,
    cancelTurn,
    restartTurn,
    changeComposerDraft,
    changeTurnPlan,
    retryDraftSave,
    syncDraftText,
    resetForSession,
  };
}
