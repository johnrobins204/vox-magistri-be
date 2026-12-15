import type { TurnCommitResultResponse } from "../../shared/lib/api";
import type { Message } from "../../types";

export interface CanonToggleProps {
  message: Message;
  onToggle: (message: Message) => void;
}

export interface AdminCardProps {
  command: Message | null;
  reply: Message | null;
  onToggleCanon: (message: Message) => void;
  commitResult?: TurnCommitResultResponse | null;
}

export interface ReceiptViewModel {
  receiptTurn: string | null;
  hasResolution: boolean;
  prompt: string | null;
  plan: Record<string, unknown> | null;
  outcomesCount: number | null;
  toolResultsCount: number | null;
  actionEvidenceCount: number | null;
  stateResult: Record<string, unknown> | null;
  audit: Record<string, unknown> | null;
  jsonEvidence: unknown;
}

export interface AdminCardViewModel {
  primary: Message;
  title: string;
  bodyText: string | null;
  receipt: ReceiptViewModel | null;
}
