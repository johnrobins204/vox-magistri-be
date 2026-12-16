import { useCallback, useEffect, useRef, useState } from "react";
import type { MutableRefObject } from "react";
import type { TurnDraft } from "../../types";

export const EMPTY_TURN_DRAFT: TurnDraft = {
  text: "",
  selected_entity_ids: [],
  editing_message_id: null,
};

export interface PersistDraftResult<TDraft> {
  draft?: TDraft;
  version?: number;
}

export interface UseTurnDraftOptions<TDraft = TurnDraft> {
  sessionId: string;
  initialDraft?: TDraft;
  initialVersion?: number;
  debounceMs?: number;
  persistDraft?: (
    sessionId: string,
    draft: TDraft,
    version: number,
  ) => Promise<PersistDraftResult<TDraft> | void>;
}

export interface UseTurnDraftResult<TDraft = TurnDraft> {
  turnDraft: TDraft;
  turnDraftRef: MutableRefObject<TDraft>;
  desiredVersionRef: MutableRefObject<number>;
  isSaving: boolean;
  saveError: string | null;
  updateDraft: (updater: TDraft | ((prev: TDraft) => TDraft)) => void;
  saveDraftNow: () => Promise<void>;
  syncFromServer: (serverDraft: TDraft, serverVersion?: number) => void;
  restoreDraft: (snapshot: TDraft) => void;
}

export function useTurnDraft<TDraft = TurnDraft>({
  sessionId,
  initialDraft = EMPTY_TURN_DRAFT as unknown as TDraft,
  initialVersion = 0,
  debounceMs = 400,
  persistDraft,
}: UseTurnDraftOptions<TDraft>): UseTurnDraftResult<TDraft> {
  const [turnDraft, setTurnDraft] = useState<TDraft>(initialDraft);
  const [isSaving, setIsSaving] = useState(false);
  const [saveError, setSaveError] = useState<string | null>(null);

  const turnDraftRef = useRef<TDraft>(initialDraft);
  const desiredVersionRef = useRef<number>(initialVersion);
  const lastPersistedVersionRef = useRef<number>(initialVersion);
  const activeSessionIdRef = useRef<string>(sessionId);
  const persistDraftRef = useRef(persistDraft);

  const debounceTimerRef = useRef<ReturnType<typeof setTimeout> | null>(null);
  const inFlightPromiseRef = useRef<Promise<void> | null>(null);
  const queuedFlushRef = useRef<boolean>(false);

  persistDraftRef.current = persistDraft;

  const clearDebounceTimer = useCallback(() => {
    if (debounceTimerRef.current !== null) {
      clearTimeout(debounceTimerRef.current);
      debounceTimerRef.current = null;
    }
  }, []);

  useEffect(() => {
    activeSessionIdRef.current = sessionId;
    clearDebounceTimer();
    queuedFlushRef.current = false;
  }, [sessionId, clearDebounceTimer]);

  useEffect(() => clearDebounceTimer, [clearDebounceTimer]);

  const saveDraftNow = useCallback(async (): Promise<void> => {
    clearDebounceTimer();

    if (!persistDraftRef.current) {
      lastPersistedVersionRef.current = desiredVersionRef.current;
      return;
    }

    if (inFlightPromiseRef.current) {
      queuedFlushRef.current = true;
      await inFlightPromiseRef.current;
      return;
    }

    if (desiredVersionRef.current <= lastPersistedVersionRef.current) {
      return;
    }

    const runSaveLoop = async () => {
      setIsSaving(true);
      setSaveError(null);

      try {
        while (
          desiredVersionRef.current > lastPersistedVersionRef.current ||
          queuedFlushRef.current
        ) {
          queuedFlushRef.current = false;
          const requestSessionId = activeSessionIdRef.current;
          const versionToSave = desiredVersionRef.current;
          const draftToSave = turnDraftRef.current;

          const result = await persistDraftRef.current!(
            requestSessionId,
            draftToSave,
            versionToSave,
          );

          if (activeSessionIdRef.current !== requestSessionId) {
            return;
          }

          const persistedResult = (result || {}) as PersistDraftResult<TDraft>;
          const confirmedVersion = persistedResult.version ?? versionToSave;
          lastPersistedVersionRef.current = Math.max(
            lastPersistedVersionRef.current,
            versionToSave,
            confirmedVersion,
          );

          if (
            persistedResult.draft !== undefined &&
            desiredVersionRef.current === versionToSave
          ) {
            turnDraftRef.current = persistedResult.draft;
            setTurnDraft(persistedResult.draft);
          }
        }
      } catch (err) {
        if (activeSessionIdRef.current === sessionId) {
          setSaveError(
            err instanceof Error ? err.message : "Failed to save turn draft",
          );
        }
        throw err;
      } finally {
        inFlightPromiseRef.current = null;
        setIsSaving(false);
      }
    };

    const promise = runSaveLoop();
    inFlightPromiseRef.current = promise;
    await promise;
  }, [clearDebounceTimer, sessionId]);

  const updateDraft = useCallback(
    (updater: TDraft | ((prev: TDraft) => TDraft)) => {
      const nextDraft =
        typeof updater === "function"
          ? (updater as (prev: TDraft) => TDraft)(turnDraftRef.current)
          : updater;

      desiredVersionRef.current += 1;
      turnDraftRef.current = nextDraft;
      setTurnDraft(nextDraft);

      clearDebounceTimer();
      debounceTimerRef.current = setTimeout(() => {
        void saveDraftNow().catch(() => {
          // Captured in saveError
        });
      }, debounceMs);
    },
    [clearDebounceTimer, debounceMs, saveDraftNow],
  );

  const syncFromServer = useCallback(
    (serverDraft: TDraft, serverVersion?: number) => {
      clearDebounceTimer();
      queuedFlushRef.current = false;
      const nextVersion = serverVersion ?? desiredVersionRef.current + 1;
      desiredVersionRef.current = nextVersion;
      lastPersistedVersionRef.current = nextVersion;
      turnDraftRef.current = serverDraft;
      setTurnDraft(serverDraft);
      setSaveError(null);
    },
    [clearDebounceTimer],
  );

  const restoreDraft = useCallback(
    (snapshot: TDraft) => {
      clearDebounceTimer();
      desiredVersionRef.current += 1;
      turnDraftRef.current = snapshot;
      setTurnDraft(snapshot);
      setSaveError(null);
      void saveDraftNow().catch(() => {
        // Captured in saveError
      });
    },
    [clearDebounceTimer, saveDraftNow],
  );

  return {
    turnDraft,
    turnDraftRef,
    desiredVersionRef,
    isSaving,
    saveError,
    updateDraft,
    saveDraftNow,
    syncFromServer,
    restoreDraft,
  };
}
