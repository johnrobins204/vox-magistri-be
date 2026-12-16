import {
  useCallback,
  useRef,
  useState,
  type Dispatch,
  type MutableRefObject,
  type SetStateAction,
} from "react";
import {
  createSession,
  generateCampaignPrompt,
  listMessages,
  openSession,
} from "../../shared/lib/api";
import {
  loadActiveId,
  loadRoster,
  removeCharacter,
  resolveActive,
  saveActiveId,
  saveRoster,
  sendableHero,
  upsertCharacter,
} from "../../shared/lib/roster";
import type { Character } from "../../shared/lib/character";
import type { CampaignSetup, Message } from "../../types";

export interface UseCampaignRosterParams {
  sessionStorageKey: string;
  draft: string;
  setSessionId: Dispatch<SetStateAction<string>>;
  setEntries: Dispatch<SetStateAction<Message[]>>;
  sortEntriesByNewest: (messages: Message[]) => Message[];
  consumedCampaignDraftRef: MutableRefObject<string | null>;
}

export function useCampaignRoster({
  sessionStorageKey,
  draft,
  setSessionId,
  setEntries,
  sortEntriesByNewest,
  consumedCampaignDraftRef,
}: UseCampaignRosterParams) {
  const [roster, setRoster] = useState<Character[]>(() => loadRoster());
  const [activeCharacterId, setActiveCharacterId] = useState<string | null>(
    () => loadActiveId(),
  );
  const [newCampaignOpen, setNewCampaignOpen] = useState(false);
  const [pendingSessionId, setPendingSessionId] = useState<string | null>(null);
  const [pendingHero, setPendingHero] = useState<Character | null>(() =>
    sendableHero(loadRoster(), loadActiveId()),
  );

  const campaignSwitchInFlightRef = useRef(false);
  const preservedCampaignDraftRef = useRef<string | null>(null);

  const character = resolveActive(roster, activeCharacterId);
  const bootstrapHeroRef = useRef({ roster, activeCharacterId });
  bootstrapHeroRef.current = { roster, activeCharacterId };

  const hasCharacter =
    sendableHero(
      bootstrapHeroRef.current.roster,
      bootstrapHeroRef.current.activeCharacterId,
    ) !== null;

  const takePreservedDraft = useCallback((): string | null => {
    const value = preservedCampaignDraftRef.current;
    preservedCampaignDraftRef.current = null;
    consumedCampaignDraftRef.current = value;
    return value;
  }, [consumedCampaignDraftRef]);

  const openNewCampaign = useCallback((hero: Character | null) => {
    setPendingHero(hero);
    setNewCampaignOpen(true);
  }, []);

  const startNewSession = useCallback(
    (hero: Character | null = sendableHero(roster, activeCharacterId)) => {
      openNewCampaign(hero);
    },
    [activeCharacterId, openNewCampaign, roster],
  );

  const handleGenerateCampaignPrompt = useCallback(
    async (brief: string, selectedIds: string[]): Promise<string> => {
      const result = await generateCampaignPrompt({
        brief,
        selected_entity_ids: selectedIds,
      });
      return result.prompt;
    },
    [],
  );

  const handleStartCampaign = useCallback(
    async (setup: CampaignSetup): Promise<void> => {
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

        localStorage.setItem(sessionStorageKey, nextId);
        saveActiveId(pendingHero?.id ?? null);
        setActiveCharacterId(pendingHero?.id ?? null);
        setEntries(sortEntriesByNewest(messageList.messages));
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
    },
    [
      draft,
      pendingHero,
      pendingSessionId,
      sessionStorageKey,
      setEntries,
      setSessionId,
      sortEntriesByNewest,
    ],
  );

  // ADR-0008 D3: a hero change at the table starts a new tale, after a confirm.
  const handleSaveCharacter = useCallback(
    (next: Character) => {
      const nextRoster = upsertCharacter(roster, next);
      saveRoster(nextRoster);
      setRoster(nextRoster);
      const saved = nextRoster.find((c) => c.id === next.id) ?? next;
      if (saved.id === character.id) {
        saveActiveId(saved.id);
        setActiveCharacterId(saved.id);
        return;
      }
      if (!window.confirm(`Start a new tale with ${saved.identity.name}?`))
        return;
      startNewSession(saved);
    },
    [character.id, roster, startNewSession],
  );

  const syncCharacterRecord = useCallback(
    (saved: Character) => {
      const nextRoster = upsertCharacter(roster, saved);
      saveRoster(nextRoster);
      setRoster(nextRoster);
    },
    [roster],
  );

  const handleSelectCharacter = useCallback(
    (idOrHero: string | Character) => {
      const target =
        typeof idOrHero === "string"
          ? roster.find((c) => c.id === idOrHero)
          : idOrHero;
      if (!target || target.id === character.id) return;
      if (!window.confirm(`Start a new tale with ${target.identity.name}?`))
        return;
      if (typeof idOrHero !== "string") {
        const nextRoster = upsertCharacter(roster, idOrHero);
        saveRoster(nextRoster);
        setRoster(nextRoster);
      }
      startNewSession(target);
    },
    [character.id, roster, startNewSession],
  );

  const removeCharacterRecord = useCallback(
    (id: string) => {
      const nextRoster = removeCharacter(roster, id);
      saveRoster(nextRoster);
      setRoster(nextRoster);
      if (id === character.id) {
        saveActiveId(null);
        setActiveCharacterId(null);
      }
    },
    [character.id, roster],
  );

  const handleDeleteCharacter = useCallback(
    (id: string) => {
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
    },
    [character.id, roster, startNewSession],
  );

  const updateCharacterFromCombat = useCallback(
    (hpCurrent: number, conditions: string[]) => {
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
    },
    [character.id],
  );

  return {
    roster,
    character,
    hasCharacter,
    bootstrapHeroRef,
    newCampaignOpen,
    setNewCampaignOpen,
    pendingSessionId,
    pendingHero,
    takePreservedDraft,
    startNewSession,
    handleGenerateCampaignPrompt,
    handleStartCampaign,
    syncCharacterRecord,
    removeCharacterRecord,
    handleSaveCharacter,
    handleSelectCharacter,
    handleDeleteCharacter,
    updateCharacterFromCombat,
  };
}
