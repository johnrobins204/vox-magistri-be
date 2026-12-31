import type { Dispatch, MutableRefObject, SetStateAction } from "react";
import type {
  TurnCommitResultResponse,
  TurnDraft,
  TurnDraftPlan,
  TurnDraftPreviewResponse,
  TurnDraftValidation,
} from "../../shared/lib/api";
import type { Message } from "../../types";
import type { useTurnInterview } from "./useTurnInterview";

export type ComposerMode = "chat" | "turn";

export interface UseTurnsLogicParams {
  sessionId: string;
  draft: string;
  setDraft: (value: string) => void;
  setErrorText: (value: string) => void;
  setMessages: Dispatch<SetStateAction<Message[]>>;
  byNewest: (messages: Message[]) => Message[];
  enqueueNarration: (identity: string, allowRetry?: boolean) => void;
  turnSessionRef: MutableRefObject<string>;
}

export interface DraftSyncController {
  turnDraftRef: MutableRefObject<TurnDraft | null>;
  activeTurnDraft: TurnDraft | null;
  desiredPromptRef: MutableRefObject<string>;
  desiredPlanRef: MutableRefObject<TurnDraftPlan>;
  desiredVersionRef: MutableRefObject<number>;
  clientPlanEditedRef: MutableRefObject<boolean>;
  draftSaving: boolean;
  saveError: boolean;
  setSaveError: Dispatch<SetStateAction<boolean>>;
  adoptTurnDraft: (next: TurnDraft, replaceLocal?: boolean) => void;
  saveDraftNow: () => Promise<boolean>;
  clearDraftRefs: (nextPrompt?: string) => void;
  resetDraftSync: () => void;
}

export interface TurnsController {
  composerMode: ComposerMode;
  activeTurnDraft: TurnDraft | null;
  interview: ReturnType<typeof useTurnInterview>;
  turnPlan: TurnDraftPlan;
  turnPreview: TurnDraftPreviewResponse | null;
  turnValidation: TurnDraftValidation | null;
  turnLocked: boolean;
  turnInFlight: boolean;
  draftSaving: boolean;
  saveError: boolean;
  commitResult: TurnCommitResultResponse | null;
  startTurn: () => Promise<void>;
  previewTurn: () => Promise<void>;
  submitDraft: () => Promise<void>;
  cancelTurn: () => Promise<void>;
  restartTurn: () => Promise<void>;
  changeComposerDraft: (value: string) => void;
  changeTurnPlan: (next: TurnDraftPlan) => void;
  retryDraftSave: () => Promise<void>;
  resetForSession: (nextSessionId: string, initialDraft: string) => void;
}

export interface TurnsProps {
  controller: TurnsController;
  draft: string;
  onSubmitChat: () => void;
  canSendChat: boolean;
  isSendingChat: boolean;
  errorText: string;
}

export interface TurnDraftStatusProps {
  draftSaving: boolean;
  saveError: boolean;
  validation: TurnDraftValidation | null;
  onRetrySave: () => void;
}

export interface TurnActionBarProps {
  mode: ComposerMode;
  inFlight: boolean;
  commitLocked: boolean;
  hasDraft: boolean;
  onStart: () => void;
  onPreview: () => void;
  onCommit: () => void;
  onCancel: () => void;
  onRestart: () => void;
}
