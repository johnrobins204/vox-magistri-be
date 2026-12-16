import { useCallback, useMemo, useRef, useState } from "react";
import {
  updateTurnDraft,
  type TurnDraft,
  type TurnDraftPlan,
  type TurnDraftValidation,
} from "../../shared/lib/api";
import type { DraftSyncController } from "./types";

export function isDraftConflict(error: unknown): boolean {
  const message = error instanceof Error ? error.message : String(error);
  return /stale_revision|draft_not_found|draft_not_active/.test(message);
}

interface UseDraftSyncParams {
  sessionId: string;
  turnSessionRef: { current: string };
  setDraft: (value: string) => void;
  setTurnPlan: (plan: TurnDraftPlan) => void;
  setTurnValidation: (validation: TurnDraftValidation | null) => void;
  setErrorText: (value: string) => void;
}

export function useDraftSync({
  sessionId,
  turnSessionRef,
  setDraft,
  setTurnPlan,
  setTurnValidation,
  setErrorText,
}: UseDraftSyncParams): DraftSyncController {
  const [draftSaving, setDraftSaving] = useState(false);
  const [saveError, setSaveError] = useState(false);

  const turnDraftRef = useRef<TurnDraft | null>(null);
  const desiredPromptRef = useRef("");
  const desiredPlanRef = useRef<TurnDraftPlan>({ steps: [] });
  const desiredVersionRef = useRef(0);
  const saveRunRef = useRef<Promise<boolean> | null>(null);
  const saveSessionRef = useRef("");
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
    [setDraft, setTurnPlan, setTurnValidation],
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
          if (version === desiredVersionRef.current) {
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
  }, [
    adoptTurnDraft,
    sessionId,
    setDraft,
    setErrorText,
    setTurnPlan,
    turnSessionRef,
  ]);

  const clearDraftRefs = useCallback(
    (nextPrompt = "") => {
      turnDraftRef.current = null;
      desiredVersionRef.current += 1;
      desiredPromptRef.current = nextPrompt;
      desiredPlanRef.current = { steps: [] };
      clientPlanEditedRef.current = false;
      setDraft(nextPrompt);
      setTurnPlan({ steps: [] });
      setSaveError(false);
    },
    [setDraft, setTurnPlan],
  );

  const resetDraftSync = useCallback(() => {
    saveRunRef.current = null;
    saveSessionRef.current = "";
    setDraftSaving(false);
    setSaveError(false);
  }, []);

  return useMemo(
    () => ({
      turnDraftRef,
      desiredPromptRef,
      desiredPlanRef,
      desiredVersionRef,
      clientPlanEditedRef,
      draftSaving,
      saveError,
      setSaveError,
      adoptTurnDraft,
      saveDraftNow,
      clearDraftRefs,
      resetDraftSync,
    }),
    [
      draftSaving,
      saveError,
      adoptTurnDraft,
      saveDraftNow,
      clearDraftRefs,
      resetDraftSync,
    ],
  );
}
