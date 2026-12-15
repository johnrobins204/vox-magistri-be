import type { TurnCommitResultResponse } from "../../shared/lib/api";
import type { Message } from "../../types";
import type { AdminCardViewModel, ReceiptViewModel } from "./types";

const BOUNDED_TEXT_MAX = 500;
const BOUNDED_JSON_MAX = 20000;

function stringMeta(message: Message | null, key: string): string | null {
  const value = message?.meta?.[key];
  return typeof value === "string" && value ? value : null;
}

function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === "object" && value !== null && !Array.isArray(value);
}

function asRecord(value: unknown): Record<string, unknown> | null {
  return isRecord(value) ? value : null;
}

function asArray(value: unknown): unknown[] | null {
  return Array.isArray(value) ? value : null;
}

function boundedText(value: unknown): string | null {
  if (typeof value === "string" && value.trim()) {
    return value.trim().slice(0, BOUNDED_TEXT_MAX);
  }
  if (typeof value === "number" || typeof value === "boolean") {
    return String(value);
  }
  return null;
}

export function boundedJson(value: unknown): string {
  try {
    const text = JSON.stringify(value, null, 2);
    if (!text) return "Unknown resolution evidence";
    if (text.length <= BOUNDED_JSON_MAX) return text;
    return `${text.slice(0, BOUNDED_JSON_MAX)}\n… evidence truncated to 20,000 characters`;
  } catch {
    return "Unknown resolution evidence";
  }
}

function transientResolution(
  commitResult: TurnCommitResultResponse,
): Record<string, unknown> {
  const committedTurn = asRecord(commitResult.committed_turn.turn);
  return {
    status: commitResult.status,
    turn_identity: commitResult.committed_turn?.identity,
    turn_id: commitResult.committed_turn?.id,
    draft_id: commitResult.committed_turn?.draft_id,
    revision: commitResult.committed_turn?.revision,
    prompt: boundedText(committedTurn?.prompt),
    plan: asRecord(committedTurn?.plan),
    action_result: commitResult.action_result ?? null,
    action_evidence: commitResult.action_evidence,
    outcomes: commitResult.outcomes,
    narration: commitResult.narration ?? null,
    advanced: commitResult.advanced,
    completed_ids: commitResult.completed_ids,
    rejected_ids: commitResult.rejected_ids,
  };
}

function resolveReceiptTurn(
  reply: Message | null,
  durableResolution: Record<string, unknown> | null,
): string | null {
  const metaTurn = reply?.meta?.turn_identity;
  if (typeof metaTurn === "string") return metaTurn;

  const resolutionTurn = durableResolution?.turn_identity;
  return typeof resolutionTurn === "string" ? resolutionTurn : null;
}

function resolveTurnResolution(
  receiptTurn: string | null,
  durableResolution: Record<string, unknown> | null,
  commitResult: TurnCommitResultResponse | null,
): Record<string, unknown> | null {
  if (durableResolution) return durableResolution;
  if (!commitResult?.committed) return null;

  const committedIdentity = commitResult.committed_turn?.identity;
  if (
    typeof committedIdentity !== "string" ||
    committedIdentity !== receiptTurn
  ) {
    return null;
  }
  return transientResolution(commitResult);
}

function formatCardTitle(
  isReceipt: boolean,
  receiptTurn: string | null,
  command: Message | null,
  reply: Message | null,
): string {
  if (isReceipt) {
    return receiptTurn
      ? `Turn ${receiptTurn} — resolved`
      : "Unknown turn — receipt";
  }
  return command?.content || stringMeta(reply, "tool") || "Admin";
}

export function buildReceiptViewModel(
  reply: Message | null,
  commitResult: TurnCommitResultResponse | null,
): ReceiptViewModel | null {
  if (reply?.meta?.receipt !== true) return null;

  const evidence = asRecord(reply.meta?.evidence);
  const durableResolution = asRecord(evidence?.resolution);
  const receiptTurn = resolveReceiptTurn(reply, durableResolution);
  const resolution = resolveTurnResolution(
    receiptTurn,
    durableResolution,
    commitResult,
  );

  return {
    receiptTurn,
    hasResolution: resolution !== null,
    prompt: boundedText(resolution?.prompt),
    plan: asRecord(resolution?.plan),
    outcomesCount: asArray(resolution?.outcomes)?.length ?? null,
    toolResultsCount: asArray(resolution?.tool_results)?.length ?? null,
    actionEvidenceCount: asArray(resolution?.action_evidence)?.length ?? null,
    stateResult: asRecord(resolution?.state_result),
    audit: asRecord(resolution?.audit),
    jsonEvidence: resolution ?? evidence ?? "Unknown resolution evidence",
  };
}

export function buildAdminCardViewModel(
  command: Message | null,
  reply: Message | null,
  commitResult: TurnCommitResultResponse | null,
): AdminCardViewModel | null {
  const primary = command ?? reply;
  if (!primary) return null;

  const receipt = buildReceiptViewModel(reply, commitResult);

  return {
    primary,
    title: formatCardTitle(
      receipt !== null,
      receipt?.receiptTurn ?? null,
      command,
      reply,
    ),
    bodyText:
      reply?.content ||
      stringMeta(reply, "error") ||
      stringMeta(command, "error"),
    receipt,
  };
}
