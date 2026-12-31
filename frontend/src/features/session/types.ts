import type {
  TurnCommitResultResponse,
  TurnDraftPlan,
  TurnDraftPreviewResponse,
} from "../../shared/lib/api";
import type {
  ManualWorldPinDraft,
  ManualWorldPinResult,
} from "../../shared/lib/manualWorldPin";
import type { Message, WorldEntity } from "../../types";

export interface NarrativeLogProps {
  messages: Message[];
  entities: WorldEntity[];
  isSending: boolean;
  narrativeOnly?: boolean;
  sessionId?: string;
  onManualPin?: (draft: ManualWorldPinDraft) => Promise<void>;
  onOpenEntityInWorldBuilder?: (entityId: string) => void;
  onToggleCanon: (message: Message) => void;
  onEdit: (message: Message, text: string) => void;
  onRegenerate: (message: Message) => void;
  commitResult?: TurnCommitResultResponse | null;
  narrationUnavailable?: boolean;
  onRetryNarration?: () => void;
}

export interface ActiveEntityMark {
  entity: WorldEntity;
  trigger: HTMLElement;
  markId: string;
}

export interface NarrativeBubbleProps {
  message: Message;
  entities: WorldEntity[];
  isSending: boolean;
  sessionId?: string;
  onManualPin?: (draft: ManualWorldPinDraft) => Promise<void>;
  onToggleCanon: (message: Message) => void;
  onEdit: (message: Message, text: string) => void;
  onRegenerate: (message: Message) => void;
  activeMarkId: string | null;
  openEntityMark: (
    entity: WorldEntity,
    trigger: HTMLElement,
    markId: string,
  ) => void;
  toggleEntityMark: (
    entity: WorldEntity,
    trigger: HTMLElement,
    markId: string,
  ) => void;
  cancelEntityLeave: () => void;
  scheduleEntityLeave: () => void;
}

export type PinStatus = "idle" | "pending" | "success" | "error";

export type { ManualWorldPinResult };

export interface ComposerProps {
  mode: "chat" | "turn";
  draft: string;
  onDraftChange: (value: string) => void;
  onSubmit?: () => void;
  onPreview?: () => void;
  onCommit?: () => void;
  onCancel?: () => void;
  onRestart?: () => void;
  onStart?: () => void;
  canSend?: boolean;
  inFlight?: boolean;
  commitLocked?: boolean;
  errorText?: string;
  preview?: TurnDraftPreviewResponse | null;
  plan?: TurnDraftPlan;
  onPlanChange?: (plan: TurnDraftPlan) => void;
  draftSaving?: boolean;
  saveError?: boolean;
  onRetrySave?: () => void;
  validation?: unknown;
}
