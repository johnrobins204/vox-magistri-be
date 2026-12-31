import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { CharacterCreator } from "./features/character-builder/CharacterCreator";
import { CharacterPanel } from "./features/character-builder/CharacterPanel";
import { CharacterRosterModal } from "./features/character-builder/CharacterRosterModal";
import { CombatTracker } from "./features/combat";
import { DiaryModal } from "./features/diary-browser";
import { CompendiumModal } from "./features/compendium-browser";
import { FeatureModal } from "./shared/shell/FeatureModal";
import { WorldBuilderModal } from "./features/world-builder";
import { SceneBar } from "./shared/ui/SceneBar";
import { loadActiveId, loadRoster } from "./shared/lib/roster";
import type { Character } from "./shared/lib/character";
import { AboutModal } from "./shared/shell/AboutModal";
import { useTurnsLogic } from "./features/turns";
import {
  CampaignExplorer,
  NewCampaignModal,
  useCampaignRoster,
} from "./features/campaign-browser";
import {
  Composer,
  NarrativeLog,
  sortEntriesByNewest,
  useSessionSync,
} from "./features/session";
import { useWorkspaceShell } from "./shared/shell/useWorkspaceShell";
import { TurnInterviewPanel } from "./features/turns/components/TurnInterviewPanel";

const SESSION_STORAGE_KEY = "vox.session_id";

function App() {
  const [draft, setDraft] = useState<string>("");
  const [errorText, setErrorText] = useState<string>("");
  const [composerMode, setComposerMode] = useState<"chat" | "turn">("chat");

  const turnSessionRef = useRef("");
  const consumedCampaignDraftRef = useRef<string | null>(null);
  const resetCombatWorkspaceRef = useRef<() => void>(() => {});

  const bootstrapHeroRef = useRef<{
    roster: Character[];
    activeCharacterId: string | null;
  } | null>(null);
  if (bootstrapHeroRef.current === null) {
    bootstrapHeroRef.current = {
      roster: loadRoster(),
      activeCharacterId: loadActiveId(),
    };
  }

  const handleSessionChanged = useCallback((nextSessionId: string) => {
    turnSessionRef.current = nextSessionId;
    resetCombatWorkspaceRef.current();
  }, []);

  const session = useSessionSync({
    sessionStorageKey: SESSION_STORAGE_KEY,
    draft,
    setDraft,
    setErrorText,
    composerMode,
    bootstrapHeroRef,
    onSessionChanged: handleSessionChanged,
  });

  const campaignRoster = useCampaignRoster({
    sessionStorageKey: SESSION_STORAGE_KEY,
    draft,
    setSessionId: session.setSessionId,
    setEntries: session.socket.setEntries,
    sortEntriesByNewest,
    consumedCampaignDraftRef,
  });

  bootstrapHeroRef.current = campaignRoster.bootstrapHeroRef.current;

  const shell = useWorkspaceShell({
    sessionId: session.sessionId,
    entities: session.entities,
    setEntities: session.setEntities,
    onNewTale: () => void campaignRoster.startNewSession(),
  });
  resetCombatWorkspaceRef.current = shell.resetCombatWorkspace;

  const turns = useTurnsLogic({
    sessionId: session.sessionId,
    draft,
    setDraft,
    setErrorText,
    setMessages: session.socket.setEntries,
    byNewest: sortEntriesByNewest,
    enqueueNarration: session.enqueueNarration,
    turnSessionRef,
  });

  useEffect(() => {
    setComposerMode(turns.composerMode);
  }, [turns.composerMode]);

  useEffect(() => {
    const preserved = campaignRoster.takePreservedDraft();
    const initialDraft = preserved !== null ? preserved : "";
    turns.resetForSession(session.sessionId, initialDraft);
    session.resetNarrationState();
    setErrorText("");
  }, [
    campaignRoster.takePreservedDraft,
    session.resetNarrationState,
    session.sessionId,
    turns.resetForSession,
  ]);

  const canSend = useMemo(
    () => draft.trim().length > 0 && !session.isSending,
    [draft, session.isSending],
  );

  return (
    <main className="playboard">
      <SceneBar
        sessionId={session.sessionId}
        socketStatus={session.socketStatus}
        modelLoaded={session.modelLoaded}
        queuePosition={session.queuePosition}
        eta={session.eta}
        onMenuAction={shell.handleMenuAction}
        onRefreshStatus={session.askStatus}
        onCancel={session.cancelActive}
      />

      <div className="board-grid">
        <section
          className="panel conversation-window"
          aria-label="Central chat"
        >
          <section id="game-table" className="thread" aria-label="Game Table">
            <h2 className="zone-heading">Game Table</h2>
            <NarrativeLog
              messages={session.socket.entries}
              entities={session.entities}
              isSending={session.isSending}
              sessionId={session.sessionId}
              onManualPin={shell.handleManualPin}
              onOpenEntityInWorldBuilder={shell.handleOpenEntityInWorldBuilder}
              onToggleCanon={session.toggleCanon}
              onEdit={session.editMessage}
              onRegenerate={session.regenerate}
              commitResult={turns.commitResult}
              narrationUnavailable={session.narrationUnavailable}
              onRetryNarration={session.retryNarration}
            />
            <Composer
              mode={turns.composerMode}
              draft={draft}
              onDraftChange={turns.changeComposerDraft}
              plan={turns.turnPlan}
              onPlanChange={turns.changeTurnPlan}
              onSubmit={session.submitNormalChat}
              canSend={canSend}
              inFlight={
                turns.composerMode === "turn"
                  ? turns.turnInFlight
                  : session.isSending
              }
              commitLocked={turns.turnLocked}
              errorText={errorText}
              preview={turns.turnPreview}
              validation={turns.turnValidation}
              onPreview={turns.previewTurn}
              onCommit={turns.submitDraft}
              onCancel={turns.cancelTurn}
              onRestart={turns.restartTurn}
              onStart={turns.startTurn}
              draftSaving={turns.draftSaving}
              saveError={turns.saveError}
              onRetrySave={turns.retryDraftSave}
            />
            <TurnInterviewPanel interview={turns.interview} />
          </section>
        </section>

        <CharacterPanel character={campaignRoster.character} />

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
              hidden={shell.combatVisible}
            >
              <CampaignExplorer
                entities={session.entities}
                sessionId={session.sessionId}
                selectedEntityId={shell.selectedEntityId}
                onEntitySelect={shell.handleSelectEntityFromExplorer}
                onCombatOpen={shell.handleOpenCombat}
              />
            </div>
            <div className="combat-workspace" hidden={!shell.combatVisible}>
              <nav
                className="combat-breadcrumb"
                aria-label="Workspace breadcrumb"
              >
                <span>Campaign Explorer</span>
                <span aria-hidden="true"> / </span>
                <strong>Combat</strong>
                {shell.combatRequested && !shell.combatActive ? (
                  <button
                    type="button"
                    className="combat-back"
                    aria-label="Back to Campaign Explorer"
                    onClick={shell.handleBackToExplorer}
                  >
                    Back to Campaign Explorer
                  </button>
                ) : null}
              </nav>
              <CombatTracker
                sessionId={session.sessionId}
                character={campaignRoster.character}
                hasCharacter={campaignRoster.hasCharacter}
                onError={setErrorText}
                onCharacterUpdate={campaignRoster.updateCharacterFromCombat}
                onActiveChange={shell.handleCombatActive}
              />
            </div>
          </div>
        </aside>
      </div>

      {errorText ? <p className="error-banner">{errorText}</p> : null}

      <FeatureModal
        feature={shell.activeFeature}
        onClose={shell.clearActiveFeature}
      />

      <DiaryModal
        open={shell.diaryOpen}
        messages={session.socket.entries}
        sessionId={session.sessionId}
        onClose={shell.closeDiary}
      />
      <CompendiumModal
        open={shell.compendiumOpen}
        onClose={shell.closeCompendium}
      />
      <WorldBuilderModal
        open={shell.worldBuilderOpen}
        sessionId={session.sessionId}
        entities={session.entities}
        focusEntityId={shell.focusEntityId}
        onFocusCleared={shell.clearFocusEntityId}
        onClose={shell.closeWorldBuilder}
        onEntitiesChange={session.setEntities}
      />
      <CharacterCreator
        open={shell.creatorOpen}
        roster={campaignRoster.roster}
        activeId={campaignRoster.character.id}
        persistToApi
        onSave={campaignRoster.handleSaveCharacter}
        onSelect={campaignRoster.handleSelectCharacter}
        onDelete={campaignRoster.handleDeleteCharacter}
        onClose={shell.closeCreator}
      />
      <CharacterRosterModal
        open={shell.rosterOpen}
        activeId={campaignRoster.character.id}
        onSelect={campaignRoster.handleSelectCharacter}
        onCharacterSaved={campaignRoster.syncCharacterRecord}
        onCharacterDeleted={campaignRoster.removeCharacterRecord}
        onClose={shell.closeRoster}
      />
      <NewCampaignModal
        open={campaignRoster.newCampaignOpen}
        character={campaignRoster.pendingHero}
        entities={session.entities}
        pendingSessionId={campaignRoster.pendingSessionId}
        onClose={() => campaignRoster.setNewCampaignOpen(false)}
        onGenerate={campaignRoster.handleGenerateCampaignPrompt}
        onStart={campaignRoster.handleStartCampaign}
      />
      {shell.aboutOpen && (
        <AboutModal open={shell.aboutOpen} onClose={shell.closeAbout} />
      )}
    </main>
  );
}

export default App;
