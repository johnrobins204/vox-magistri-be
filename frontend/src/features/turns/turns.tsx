import { Composer } from "../session/Composer";
import { TurnActionBar } from "./components/TurnActionBar";
import { TurnDraftStatus } from "./components/TurnDraftStatus";
import type { TurnsProps } from "./types";

export function Turns({
  controller,
  draft,
  onSubmitChat,
  canSendChat,
  isSendingChat,
  errorText,
}: TurnsProps) {
  const {
    composerMode,
    turnPlan,
    turnPreview,
    turnValidation,
    turnLocked,
    turnInFlight,
    draftSaving,
    saveError,
    startTurn,
    previewTurn,
    submitDraft,
    cancelTurn,
    restartTurn,
    changeComposerDraft,
    changeTurnPlan,
    retryDraftSave,
  } = controller;

  return (
    <div className="turns-workspace">
      <TurnDraftStatus
        draftSaving={draftSaving}
        saveError={saveError}
        validation={turnValidation}
        onRetrySave={retryDraftSave}
      />
      <Composer
        mode={composerMode}
        draft={draft}
        onDraftChange={changeComposerDraft}
        plan={turnPlan}
        onPlanChange={changeTurnPlan}
        onSubmit={onSubmitChat}
        canSend={canSendChat}
        inFlight={composerMode === "turn" ? turnInFlight : isSendingChat}
        commitLocked={turnLocked}
        errorText={errorText}
        preview={turnPreview}
        validation={turnValidation}
        onPreview={previewTurn}
        onCommit={submitDraft}
        onCancel={cancelTurn}
        onRestart={restartTurn}
        onStart={startTurn}
        draftSaving={draftSaving}
        saveError={saveError}
        onRetrySave={retryDraftSave}
      />
      <TurnActionBar
        mode={composerMode}
        inFlight={composerMode === "turn" ? turnInFlight : isSendingChat}
        commitLocked={turnLocked}
        hasDraft={draft.trim().length > 0 || turnPlan.steps.length > 0}
        onStart={startTurn}
        onPreview={previewTurn}
        onCommit={submitDraft}
        onCancel={cancelTurn}
        onRestart={restartTurn}
      />
    </div>
  );
}
