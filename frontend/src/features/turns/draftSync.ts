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

function isDraftInSync(
  server: TurnDraft,
  prompt: string,
  plan: TurnDraftPlan,
): boolean {
  return (
    server.prompt === prompt &&
    JSON.stringify(server.plan) === JSON.stringify(plan)
  );
}

interface DraftSaveRefs {
  turnDraftRef: { current: TurnDraft | null };
  desiredPromptRef: { current: string };
  desiredPlanRef: { current: TurnDraftPlan };
  desiredVersionRef: { current: number };
  turnSessionRef: { current: string };
}

interface DraftSaveCallbacks {
  adoptTurnDraft: (next: TurnDraft, replaceLocal?: boolean) => void;
  setDraft: (value: string) => void;
  setTurnPlan: (plan: TurnDraftPlan) => void;
  setDraftSaving: (saving: boolean) => void;
  setSaveError: (hasError: boolean) => void;
  setErrorText: (value: string) => void;
}

function reconcileSavedDraft(
  draft: TurnDraft,
  version: number,
  refs: DraftSaveRefs,
  callbacks: DraftSaveCallbacks,
): void {
  callbacks.adoptTurnDraft(draft);
  if (version === refs.desiredVersionRef.current) {
    refs.desiredPromptRef.current = draft.prompt;
    refs.desiredPlanRef.current = draft.plan;
    callbacks.setDraft(draft.prompt);
    callbacks.setTurnPlan(draft.plan);
    return;
  }
  refs.desiredPlanRef.current = {
    ...draft.plan,
    steps: refs.desiredPlanRef.current.steps,
  };
}

async function runSaveStep(
  sessionId: string,
  operationSession: string,
  refs: DraftSaveRefs,
  callbacks: DraftSaveCallbacks,
): Promise<"continue" | "done" | "failed"> {
  const server = refs.turnDraftRef.current;
  if (!sessionId || !server || server.lifecycle !== "active") return "done";

  const prompt = refs.desiredPromptRef.current;
  const plan = refs.desiredPlanRef.current;
  const version = refs.desiredVersionRef.current;
  if (isDraftInSync(server, prompt, plan)) return "done";

  callbacks.setDraftSaving(true);
  callbacks.setSaveError(false);
  try {
    const response = await updateTurnDraft(
      sessionId,
      server.draft_id,
      server.revision,
      prompt,
      plan,
    );
    if (refs.turnSessionRef.current !== operationSession) return "failed";
    reconcileSavedDraft(response.draft, version, refs, callbacks);
    return "continue";
  } catch (error) {
    if (refs.turnSessionRef.current !== operationSession) return "failed";
    callbacks.setSaveError(true);
    callbacks.setErrorText(
      error instanceof Error ? error.message : "Draft update failed",
    );
    return "failed";
  } finally {
    if (refs.turnSessionRef.current === operationSession) {
      callbacks.setDraftSaving(false);
    }
  }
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
  const [activeTurnDraft, setActiveTurnDraft] =
    useState<TurnDraft | null>(null);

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
      setActiveTurnDraft(next);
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
    const refs: DraftSaveRefs = {
      turnDraftRef,
      desiredPromptRef,
      desiredPlanRef,
      desiredVersionRef,
      turnSessionRef,
    };
    const callbacks: DraftSaveCallbacks = {
      adoptTurnDraft,
      setDraft,
      setTurnPlan,
      setDraftSaving,
      setSaveError,
      setErrorText,
    };
    const run = (async () => {
      while (true) {
        const result = await runSaveStep(
          sessionId,
          operationSession,
          refs,
          callbacks,
        );
        if (result !== "continue") return result === "done";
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
      setActiveTurnDraft(null);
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
      activeTurnDraft,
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
      activeTurnDraft,
      draftSaving,
      saveError,
      adoptTurnDraft,
      saveDraftNow,
      clearDraftRefs,
      resetDraftSync,
    ],
  );
}
