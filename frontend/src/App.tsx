import { useCallback, useRef, useState } from "react";
import type {
  CampaignSetup,
  ModalKind,
  SessionCreateResp,
  TurnDraft,
} from "./types";
import { useCharacterRoster } from "./hooks/useCharacterRoster";
import { useTurnDraft, EMPTY_TURN_DRAFT } from "./hooks/useTurnDraft";
import { useCampaignSession } from "./hooks/useCampaignSession";
import { useSessionSocket } from "./hooks/useSessionSocket";
import AboutModal from "./components/AboutModel"; // Rename file to AboutModal.tsx when updating component filenames
// import NarrativeLog from "./components/NarrativeLog";
// import Composer from "./components/Composer";
// import CharacterPanel from "./components/CharacterPanel";
// import DiaryModal from "./components/DiaryModal";
// import FeatureModal from "./components/FeatureModal";
// import WorldBuilderModal from "./components/WorldBuilderModal";
// import NewCampaignModal from "./components/NewCampaignModal";
// import CharacterCreator from "./components/CharacterCreator";
// import CharacterRosterModal from "./components/CharacterRosterModal";
// import SpeciesBrowser from "./components/SpeciesBrowser";

export interface AppApiClient {
  loadCampaign: (sessionId: string) => Promise<{
    sessionId: string;
    capabilities?: Record<string, unknown>;
    draft: TurnDraft;
    version?: number;
  }>;
  createCampaign: (
    setup: CampaignSetup,
  ) => Promise<SessionCreateResp & { draft?: TurnDraft; version?: number }>;
  persistDraft?: (
    sessionId: string,
    draft: TurnDraft,
    version: number,
  ) => Promise<{ draft?: TurnDraft; version?: number } | void>;
  submitTurn: (
    sessionId: string,
    draft: TurnDraft,
    characterId: string | null,
  ) => Promise<void>;
}

const DEFAULT_API_CLIENT: AppApiClient = {
  loadCampaign: async (sessionId) => ({
    sessionId,
    draft: EMPTY_TURN_DRAFT,
    version: 0,
  }),
  createCampaign: async () => ({
    session_id: crypto.randomUUID(),
    capabilities: {},
    draft: EMPTY_TURN_DRAFT,
    version: 0,
  }),
  submitTurn: async () => {},
};

export interface AppProps {
  initialSessionId?: string;
  api?: AppApiClient;
}

export default function App({
  initialSessionId = "default",
  api = DEFAULT_API_CLIENT,
}: AppProps) {
  const [activeModal, setActiveModal] = useState<ModalKind | null>(null);
  const [sessionId, setSessionId] = useState<string>(initialSessionId);

  const roster = useCharacterRoster();

  const draft = useTurnDraft<TurnDraft>({
    sessionId,
    persistDraft: api.persistDraft,
  });

  // Keep latest draft actions accessible to campaign callbacks without recreating handlers
  const draftActionsRef = useRef({
    syncFromServer: draft.syncFromServer,
    restoreDraft: draft.restoreDraft,
  });
  draftActionsRef.current = {
    syncFromServer: draft.syncFromServer,
    restoreDraft: draft.restoreDraft,
  };

  const campaign = useCampaignSession<TurnDraft>({
    initialSessionId,
    getCurrentDraft: () => draft.turnDraftRef.current,
    loadCampaign: api.loadCampaign,
    createCampaignRequest: api.createCampaign,
    onCampaignActivated: (result) => {
      setSessionId(result.sessionId);
      draftActionsRef.current.syncFromServer(result.draft, result.version);
      setActiveModal(null);
    },
    onRollbackDraft: (preservedDraft) => {
      draftActionsRef.current.restoreDraft(preservedDraft);
    },
  });

  const socket = useSessionSocket({
    sessionId: campaign.sessionId,
    onTurnDone: () => {
      draft.syncFromServer(EMPTY_TURN_DRAFT);
    },
  });

  const handleSubmitTurn = useCallback(async () => {
    const snapshot = draft.turnDraftRef.current;
    if (!snapshot.text.trim()) {
      return;
    }
    await draft.saveDraftNow();
    await api.submitTurn(
      campaign.sessionId,
      snapshot,
      roster.activeCharacterId,
    );
    draft.syncFromServer(EMPTY_TURN_DRAFT);
  }, [api, campaign.sessionId, draft, roster.activeCharacterId]);

  const closeModal = useCallback(() => setActiveModal(null), []);

  return (
    <div className="playboard">
      <header className="playboard-header">
        <div className="playboard-header__meta">
          <span data-testid="connection-state">{socket.connectionState}</span>
          {campaign.pendingSessionId && (
            <span data-testid="campaign-switching">Switching campaign…</span>
          )}
          {socket.queueStatus.queuePosition !== null && (
            <span data-testid="queue-position">
              Queue #{socket.queueStatus.queuePosition}
            </span>
          )}
        </div>

        <nav className="playboard-header__actions">
          <button type="button" onClick={() => setActiveModal("newCampaign")}>
            New Campaign
          </button>
          <button
            type="button"
            onClick={() => setActiveModal("characterRoster")}
          >
            Roster ({roster.characters.length})
          </button>
          <button type="button" onClick={() => setActiveModal("worldBuilder")}>
            World
          </button>
          <button type="button" onClick={() => setActiveModal("diary")}>
            Diary
          </button>
          <button type="button" onClick={() => setActiveModal("about")}>
            About
          </button>
        </nav>
      </header>

      <main className="playboard-main">
        {/* <NarrativeLog
              entries={socket.entries}
              streamingByMessageId={socket.streamingByMessageId}
            /> */}
        {/* <Composer
              draft={draft.turnDraft}
              isSaving={draft.isSaving}
              onChange={draft.updateDraft}
              onSubmit={handleSubmitTurn}
            /> */}
      </main>

      <aside className="playboard-sidebar">
        {/* <CharacterPanel
              character={roster.activeCharacter}
              onOpenCreator={() => setActiveModal("characterCreator")}
              onOpenRoster={() => setActiveModal("characterRoster")}
            /> */}
      </aside>

      {activeModal === "about" && <AboutModal onClose={closeModal} />}
      {/* {activeModal === "diary" && <DiaryModal onClose={closeModal} />} */}
      {/* {activeModal === "feature" && <FeatureModal onClose={closeModal} />} */}
      {/* {activeModal === "worldBuilder" && <WorldBuilderModal onClose={closeModal} />} */}
      {/* {activeModal === "newCampaign" && (
            <NewCampaignModal
              onClose={closeModal}
              onCreate={campaign.createCampaign}
              isSubmitting={campaign.isSwitching}
              error={campaign.switchError}
            />
          )} */}
      {/* {activeModal === "characterCreator" && <CharacterCreator onClose={closeModal} />} */}
      {/* {activeModal === "characterRoster" && <CharacterRosterModal onClose={closeModal} />} */}
      {/* {activeModal === "speciesBrowser" && <SpeciesBrowser onClose={closeModal} />} */}
    </div>
  );
}
