import { useState } from 'react'
import type { Message } from '../../types'
import type { TurnCommitResultResponse } from '../../lib/api'
import { isCanon } from '../../lib/corrections'
import '../../styles/modules/ReceiptDiagnostic.module.css'

interface CanonToggleProps {
  message: Message
  onToggle: (message: Message) => void
}

export function CanonToggle({ message, onToggle }: CanonToggleProps) {
  const canon = isCanon(message)
  return (
    <button
      type="button"
      className="ghost canon-toggle"
      title={canon ? 'Mark this entry as not canon' : 'Mark this entry as canon'}
      onClick={() => onToggle(message)}
    >
      {canon ? 'Canon' : 'Not canon'}
    </button>
  )
}

interface AdminCardProps {
  command: Message | null
  reply: Message | null
  onToggleCanon: (message: Message) => void
  commitResult?: TurnCommitResultResponse | null
}

function stringMeta(message: Message | null, key: string): string | null {
  const value = message?.meta?.[key]
  return typeof value === 'string' && value ? value : null
}

function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === 'object' && value !== null && !Array.isArray(value)
}

function boundedText(value: unknown): string | null {
  if (typeof value === 'string' && value.trim()) return value.trim().slice(0, 500)
  if (typeof value === 'number' || typeof value === 'boolean') return String(value)
  return null
}

function transientResolution(commitResult: TurnCommitResultResponse): Record<string, unknown> {
  const committedTurn = isRecord(commitResult.committed_turn.turn) ? commitResult.committed_turn.turn : null
  return {
    status: commitResult.status,
    turn_identity: commitResult.committed_turn?.identity,
    turn_id: commitResult.committed_turn?.id,
    draft_id: commitResult.committed_turn?.draft_id,
    revision: commitResult.committed_turn?.revision,
    prompt: boundedText(committedTurn?.prompt),
    plan: isRecord(committedTurn?.plan) ? committedTurn.plan : null,
    action_result: commitResult.action_result ?? null,
    action_evidence: commitResult.action_evidence,
    outcomes: commitResult.outcomes,
    narration: commitResult.narration ?? null,
    advanced: commitResult.advanced,
    completed_ids: commitResult.completed_ids,
    rejected_ids: commitResult.rejected_ids,
  }
}

function boundedJson(value: unknown): string {
  try {
    const text = JSON.stringify(value, null, 2)
    if (!text) return 'Unknown resolution evidence'
    if (text.length <= 20000) return text
    return `${text.slice(0, 20000)}\n… evidence truncated to 20,000 characters`
  } catch {
    return 'Unknown resolution evidence'
  }
}

/** One collapsible card per admin command: header = command, body = reply (ADR-0015). */
export function AdminCard({ command, reply, onToggleCanon, commitResult = null }: AdminCardProps) {
  const [collapsed, setCollapsed] = useState(false)
  const primary = command ?? reply
  if (!primary) return null

  const receipt = reply?.meta?.receipt === true
  const evidence = isRecord(reply?.meta?.evidence) ? reply.meta!.evidence as Record<string, unknown> : null
  const durableResolution = evidence && isRecord(evidence.resolution) ? evidence.resolution : null
  const receiptTurn = typeof reply?.meta?.turn_identity === 'string'
    ? reply.meta.turn_identity
    : durableResolution && typeof durableResolution.turn_identity === 'string'
      ? durableResolution.turn_identity
      : null
  const fallbackMatches = commitResult?.committed
    && typeof commitResult.committed_turn?.identity === 'string'
    && receiptTurn === commitResult.committed_turn.identity
  const resolution = durableResolution ?? (receipt && fallbackMatches ? transientResolution(commitResult!) : null)

  const title = receipt
    ? receiptTurn ? `Turn ${receiptTurn} — resolved` : 'Unknown turn — receipt'
    : command?.content || stringMeta(reply, 'tool') || 'Admin'
  const bodyText = reply?.content || stringMeta(reply, 'error') || stringMeta(command, 'error')
  const prompt = resolution ? boundedText(resolution.prompt) : null
  const plan = resolution && isRecord(resolution.plan) ? resolution.plan : null
  const outcomes = resolution && Array.isArray(resolution.outcomes) ? resolution.outcomes : null
  const toolResults = resolution && Array.isArray(resolution.tool_results) ? resolution.tool_results : null
  const actionEvidence = resolution && Array.isArray(resolution.action_evidence) ? resolution.action_evidence : null
  const stateResult = resolution && isRecord(resolution.state_result) ? resolution.state_result : null
  const audit = resolution && isRecord(resolution.audit) ? resolution.audit : null
  const showResolution = receipt
  const jsonEvidence = resolution
    ? resolution
    : evidence
      ? evidence
      : 'Unknown resolution evidence'

  return (
    <article className={`admin-card${isCanon(primary) ? '' : ' non-canon'}`}>
      <header>
        <button
          type="button"
          className="ghost admin-card-toggle"
          aria-expanded={!collapsed}
          onClick={() => setCollapsed((value) => !value)}
        >
          {title}
        </button>
        <CanonToggle message={primary} onToggle={onToggleCanon} />
      </header>
      {collapsed ? null : (
        <div className="admin-card-body">
          {bodyText ? <div className="admin-card-text">{bodyText}</div> : null}
          {showResolution ? (
            <div className="receipt-summary">
              {receiptTurn ? null : <div className="receipt-diagnostic">Unknown turn identity</div>}
              {prompt ? <div><strong>Final intent:</strong> {prompt}</div> : null}
              {plan ? <div><strong>Committed plan:</strong> <span>{boundedJson(plan)}</span></div> : null}
              {outcomes ? <div><strong>Ordered outcomes:</strong> {outcomes.length}</div> : null}
              {toolResults ? <div><strong>Tool/slash results:</strong> {toolResults.length}</div> : null}
              {actionEvidence ? <div><strong>Action evidence:</strong> {actionEvidence.length}</div> : null}
              {stateResult ? <div><strong>State result:</strong> {boundedJson(stateResult)}</div> : null}
              {audit ? <div><strong>Audit:</strong> {boundedJson(audit)}</div> : null}
              {!resolution ? <div className="receipt-diagnostic">Resolution evidence unavailable</div> : null}
              <details className="receipt-evidence">
                <summary>Show your work</summary>
                <pre>{boundedJson(jsonEvidence)}</pre>
              </details>
            </div>
          ) : null}
        </div>
      )}
    </article>
  )
}
