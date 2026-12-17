import {
  useCallback,
  useRef,
  useState,
  type Dispatch,
  type SetStateAction,
} from "react";
import type { FeatureKey } from "./FeatureModal";
import type { MenuAction } from "./Menu";
import {
  submitManualWorldPin,
  type ManualWorldPinDraft,
} from "../lib/manualWorldPin";
import type { WorldEntity } from "../../types";

export interface UseWorkspaceShellParams {
  sessionId: string;
  entities: WorldEntity[];
  setEntities: Dispatch<SetStateAction<WorldEntity[]>>;
  onNewTale: () => void;
}

export function useWorkspaceShell({
  sessionId,
  entities,
  setEntities,
  onNewTale,
}: UseWorkspaceShellParams) {
  const [activeFeature, setActiveFeature] = useState<FeatureKey | null>(null);
  const [worldBuilderOpen, setWorldBuilderOpen] = useState(false);
  const [focusEntityId, setFocusEntityId] = useState<string | null>(null);
  const [selectedEntityId, setSelectedEntityId] = useState<string | null>(null);
  const [diaryOpen, setDiaryOpen] = useState(false);
  const [compendiumOpen, setCompendiumOpen] = useState(false);
  const [creatorOpen, setCreatorOpen] = useState(false);
  const [rosterOpen, setRosterOpen] = useState(false);
  const [aboutOpen, setAboutOpen] = useState(false);

  const [combatRequested, setCombatRequested] = useState(false);
  const [combatActive, setCombatActive] = useState(false);
  const combatActiveRef = useRef(false);
  const manualPinInFlightRef = useRef(false);

  const combatVisible = combatActive || combatRequested;

  const handleCombatActive = useCallback((active: boolean) => {
    if (!active && combatActiveRef.current) {
      setCombatRequested(false);
    }
    combatActiveRef.current = active;
    setCombatActive(active);
  }, []);

  const resetCombatWorkspace = useCallback(() => {
    setCombatRequested(false);
    combatActiveRef.current = false;
    setCombatActive(false);
  }, []);

  const handleManualPin = useCallback(
    async (draftPin: ManualWorldPinDraft): Promise<void> => {
      if (!sessionId)
        throw new Error("Create or restore a session before pinning");
      if (manualPinInFlightRef.current)
        throw new Error("A world pin is already in progress");

      manualPinInFlightRef.current = true;
      try {
        const created = await submitManualWorldPin({
          ...draftPin,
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
    [sessionId, setEntities],
  );

  const handleOpenEntityInWorldBuilder = useCallback(
    (entityId: string) => {
      const matched = entities.find((entity) => entity.id === entityId);
      if (!matched || matched.status === "rejected") return;
      setSelectedEntityId(entityId);
      setFocusEntityId(entityId);
      setWorldBuilderOpen(true);
    },
    [entities],
  );

  const handleSelectEntityFromExplorer = useCallback(
    (entityId: string | null) => {
      setSelectedEntityId(entityId);
      if (!entityId) return;
      setFocusEntityId(entityId);
      setWorldBuilderOpen(true);
    },
    [],
  );

  const handleOpenCombat = useCallback(() => {
    if (!combatActive) setCombatRequested(true);
  }, [combatActive]);

  const handleBackToExplorer = useCallback(() => {
    setCombatRequested(false);
  }, []);

  const handleMenuAction = useCallback(
    (action: MenuAction) => {
      if (action === "new-tale") {
        onNewTale();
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
      if (action === "compendium") {
        setCompendiumOpen(true);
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
    },
    [onNewTale],
  );

  return {
    activeFeature,
    clearActiveFeature: () => setActiveFeature(null),
    worldBuilderOpen,
    openWorldBuilder: () => setWorldBuilderOpen(true),
    closeWorldBuilder: () => setWorldBuilderOpen(false),
    focusEntityId,
    clearFocusEntityId: () => setFocusEntityId(null),
    selectedEntityId,
    diaryOpen,
    openDiary: () => setDiaryOpen(true),
    closeDiary: () => setDiaryOpen(false),
    compendiumOpen,
    openCompendium: () => setCompendiumOpen(true),
    closeCompendium: () => setCompendiumOpen(false),
    creatorOpen,
    openCreator: () => setCreatorOpen(true),
    closeCreator: () => setCreatorOpen(false),
    rosterOpen,
    openRoster: () => setRosterOpen(true),
    closeRoster: () => setRosterOpen(false),
    aboutOpen,
    openAbout: () => setAboutOpen(true),
    closeAbout: () => setAboutOpen(false),
    combatRequested,
    combatActive,
    combatVisible,
    handleCombatActive,
    resetCombatWorkspace,
    handleManualPin,
    handleOpenEntityInWorldBuilder,
    handleSelectEntityFromExplorer,
    handleOpenCombat,
    handleBackToExplorer,
    handleMenuAction,
  };
}
