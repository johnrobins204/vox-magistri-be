import { useCallback, useEffect, useRef, useState } from "react";
import {
  advanceEncounter,
  endEncounter,
  getEncounter,
  removeEncounterParticipant,
  startEncounter,
  updateEncounterParticipant,
} from "../../shared/lib/api";
import type {
  CombatSide,
  Encounter,
  EncounterParticipantCreate,
} from "../../types";
import {
  buildBeginParticipants,
  createPlayerParticipant,
  findLinkedCharacterState,
} from "./combatLogic";
import type { CombatLoadState, CombatTrackerProps } from "./types";

export function useCombat({
  sessionId,
  character,
  hasCharacter,
  onError,
  onCharacterUpdate,
  onActiveChange,
}: CombatTrackerProps) {
  const [encounter, setEncounter] = useState<Encounter | null>(null);
  const [setup, setSetup] = useState<EncounterParticipantCreate[]>([]);
  const [name, setName] = useState("");
  const [side, setSide] = useState<CombatSide>("hostile");
  const [initiative, setInitiative] = useState(10);
  const [hp, setHp] = useState(10);
  const [busy, setBusy] = useState(false);
  const [loadState, setLoadState] = useState<CombatLoadState>("pending");
  const [loadError, setLoadError] = useState("");
  const [loadVersion, setLoadVersion] = useState(0);

  const onActiveChangeRef = useRef(onActiveChange);
  onActiveChangeRef.current = onActiveChange;

  useEffect(() => {
    void loadVersion;
    if (!sessionId) {
      onActiveChangeRef.current?.(false);
      return;
    }
    let mounted = true;
    setLoadState("pending");
    setLoadError("");
    setEncounter(null);
    setSetup([]);
    onActiveChangeRef.current?.(false);
    void getEncounter(sessionId)
      .then((value) => {
        if (mounted) {
          setEncounter(value);
          setLoadState("ready");
        }
      })
      .catch((error) => {
        if (mounted) {
          setEncounter(null);
          onActiveChangeRef.current?.(false);
          setLoadError(
            error instanceof Error ? error.message : "Failed to load encounter",
          );
          setLoadState("error");
        }
      });
    return () => {
      mounted = false;
    };
  }, [sessionId, loadVersion]);

  useEffect(() => {
    if (onActiveChange) onActiveChange(encounter !== null);
  }, [encounter, onActiveChange]);

  const run = useCallback(
    async (action: () => Promise<Encounter | null>): Promise<boolean> => {
      setBusy(true);
      try {
        const next = await action();
        setEncounter(next);
        const linked = findLinkedCharacterState(next);
        if (linked) onCharacterUpdate(linked.hpCurrent, linked.conditions);
        return true;
      } catch (error) {
        onError(error instanceof Error ? error.message : "Combat action failed");
        return false;
      } finally {
        setBusy(false);
      }
    },
    [onCharacterUpdate, onError],
  );

  const addSetupParticipant = useCallback(() => {
    const trimmed = name.trim();
    if (!trimmed) return;
    setSetup((current) => [
      ...current,
      {
        name: trimmed,
        side,
        initiative,
        hp_current: hp,
        hp_max: hp,
        conditions: [],
        character_link: false,
      },
    ]);
    setName("");
  }, [name, side, initiative, hp]);

  const removeSetupIndex = useCallback((index: number) => {
    setSetup((current) => current.filter((_, row) => row !== index));
  }, []);

  const addPlayer = useCallback(() => {
    if (!hasCharacter) return;
    setSetup((current) => {
      const withoutExisting = current.filter(
        (participant) => !participant.character_link,
      );
      return [createPlayerParticipant(character), ...withoutExisting];
    });
  }, [character, hasCharacter]);

  const begin = useCallback(() => {
    const participants = buildBeginParticipants(setup, character, hasCharacter);
    if (participants.length === 0) return;
    void run(() => startEncounter(sessionId, participants)).then((success) => {
      if (success) setSetup([]);
    });
  }, [setup, character, hasCharacter, run, sessionId]);

  const updateHp = useCallback(
    (participantId: string, nextHp: number) =>
      run(() =>
        updateEncounterParticipant(sessionId, participantId, {
          hp_current: nextHp,
        }),
      ),
    [run, sessionId],
  );

  const updateConditions = useCallback(
    (participantId: string, conditions: string[]) =>
      run(() =>
        updateEncounterParticipant(sessionId, participantId, { conditions }),
      ),
    [run, sessionId],
  );

  const removeParticipant = useCallback(
    (participantId: string) => {
      void run(() => removeEncounterParticipant(sessionId, participantId));
    },
    [run, sessionId],
  );

  const advanceTurn = useCallback(() => {
    void run(() => advanceEncounter(sessionId));
  }, [run, sessionId]);

  const handleEndCombat = useCallback(async () => {
    setBusy(true);
    try {
      await endEncounter(sessionId);
      setEncounter(null);
      if (onActiveChange) onActiveChange(false);
    } catch (error) {
      onError(
        error instanceof Error ? error.message : "Failed to end combat",
      );
    } finally {
      setBusy(false);
    }
  }, [sessionId, onActiveChange, onError]);

  const retryLoad = useCallback(() => {
    setLoadVersion((value) => value + 1);
  }, []);

  return {
    encounter,
    setup,
    name,
    side,
    initiative,
    hp,
    busy,
    loadState,
    loadError,
    setName,
    setSide,
    setInitiative,
    setHp,
    addSetupParticipant,
    removeSetupIndex,
    addPlayer,
    begin,
    updateHp,
    updateConditions,
    removeParticipant,
    advanceTurn,
    handleEndCombat,
    retryLoad,
  };
}
