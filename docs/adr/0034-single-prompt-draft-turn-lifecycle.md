---
id: ADR-0034
status: accepted
date: 2026-12-06
requirement: REQ-0052
supersedes: null
superseded_by: null
---

# Single-Prompt Draft-Turn Lifecycle

## Context

[REQ-0052](../requirements/LOG.md#req-0052) replaces REQ-0047's immediate turn
form. `App.tsx` mounts `PlayerTurnPanel` beside `Composer`; the panel exposes
kind/tool/args/target and immediately posts. `TurnWorkflowService.execute`
performs tool, message and advancement operations separately. The current flow
has neither an editable draft nor an atomic commit boundary.

Triggers: this crosses UX, tools and persistence, changes lifecycle semantics,
and has viable client- and server-owned drafts. Patterns:
PAT-ARCH-001/002/004/005/008/016/018 and proposed PAT-ARCH-020/021.

## Decision Drivers

Scores are 1–5; totals are `sum(weight × score / 5)`.

| Dimension | Weight | Why it matters here |
|---|---:|---|
| Simplicity / smallest edit | 15 | Part-time project; do not add a subsystem. |
| Reversibility | 10 | REQ-0052 revises proposed workflow work. |
| Maintainability | 10 | Draft lifecycle, legality and rendering must have distinct owners. |
| Existing patterns/dependencies | 8 | Reuse Pydantic, SQLite, Protocol, tools and mutations. |
| Fun / learning | 4 | Bounded workflow state-machine learning. |
| Performance / scalability | 2 | LLM time dominates draft I/O. |
| Security hardening | 2 | Existing local-token and closed-model boundaries suffice. |
| Single-surface UX | 20 | One prompt/output is a MUST. |
| Draft/commit integrity | 20 | Editing, isolation and atomic commit are required. |
| Tool/workflow integration | 9 | Reuse roll/attack/action-economy owners. |

## Considered Options

1. **Server-owned draft document with one commit boundary.** Keep a nullable
   validated draft on the session, drive it through start/update/preview/
   cancel/commit actions, and commit effects plus the immutable turn record in
   one store transaction.
2. **Client-owned ephemeral draft.** Keep edits in React, use server calls for
   read-only guidance, and send the complete draft once to an explicit commit.
3. **Status quo.** Keep `PlayerTurnPanel`, immediate `/turn` execution and the
   separate composer.

## Rubric Scoring

| Dimension | Option 1 | Option 2 | Option 3 |
|---|---|---|---|
| Simplicity 15 | 3 — needs draft JSON, methods and migration | 5 — uses React state; no migration | 5 — no edit |
| Reversibility 10 | 3 — additive PAT-ARCH-008 field | 4 — only UI draft disappears; commit changes remain | 5 — no change |
| Maintainability 10 | 5 — one `TurnDraftService` owns lifecycle | 3 — splits rules across React and service | 2 — panel and immediate `execute` stay coupled |
| Existing patterns 8 | 4 — reuses Protocol, Pydantic, tools and atomic mutations | 5 — reuses current UI and `/turn` | 3 — fails draft/one-prompt requirement |
| Fun 4 | 3 — bounded persistence state machine | 3 — UI state machine | 2 — none |
| Performance 2 | 4 — one small JSON read/write; LLM dominates | 5 — no draft I/O | 4 — current path |
| Security 2 | 4 — server validates draft inside current token boundary | 3 — trusts complete draft only after commit validation | 4 — current boundary |
| Single-surface UX 20 | 5 — UI is independent of draft internals | 5 — meets it with local state | 1 — `App.tsx` has panel, composer and chat tab |
| Draft/commit integrity 20 | 5 — detects stale commits; effects/audit/draft commit together | 2 — reload loss and browser-led races | 1 — current execute has separate tool/message/advance operations |
| Tool/workflow integration 9 | 5 — PAT-ARCH-020/021 own commit execution | 4 — guidance tools are client-coordinated | 3 — only immediate execute exists |

| Option | Weighted total |
|---|---:|
| 1 | **86.0** |
| 2 | 77.8 |
| 3 | 52.0 |

## Decision Outcome

Choose option 1. Gameplay has one composer and output; the turn panel and separate
visible free-chat workspace are removed. One typed structural workflow endpoint
handles `start_turn`, draft updates/read-only preview, cancel/restart and
explicit `commit_turn`, without command-specific routes.

A session-scoped `TurnDraftService` validates copied draft state. `start_turn`
creates a revision-bearing draft; preview/tool calls are read-only and never
invoke mutating attack/action-economy effects. The existing
`TurnWorkflowService` and PAT-ARCH-021 remain the commit-time dispatch owners.
At commit, one store transaction revalidates the draft and persists the
immutable turn document, coupled effects and audit, then marks/removes the
draft. Committed turns have no in-place edit API. Narration is post-commit
display state, matching PAT-ARCH-021.

Trade-off: an additive draft field/service costs more than React state, but
server authority and atomic commit win the explicit integrity requirement.

## Consequences

- Positive: one accessible composer/output, editable drafts, auditable
  lifecycle and no pre-commit mutations.
- Negative: one migration and store/service seam; old clients need a
  compatibility view.
- Follow-up: previews must be pure; random rolls occur only at commit unless a
  locked-seed design is separately approved.

## Pattern Impact

Creates PAT-ARCH-022 and revises proposed PAT-ARCH-020/021; PAT-ARCH-022 is
accepted by the requirement owner. PAT-ARCH-020 dispatches at commit and
PAT-ARCH-021 owns action economy.

## Human Decisions

| Concern | Accepted decision |
|---|---|
| Draft contents | The composer prompt and the server-normalized ordered plan are editable. Players may revise, reorder, add, remove or replace plan steps, including their tool arguments and targets. Server-owned identity, revision, lifecycle and validation metadata remain immutable. |
| Start trigger | The first prompt submission auto-starts or resumes the draft. Explicit `start_turn` remains available to clients and agents. |
| Preview/roll display | Preview may produce disposable dice samples for guidance. Samples are never persisted or used as committed rolls; authoritative dice are rolled at commit. |
| Cancel/restart | Cancel tombstones the draft and restart immediately creates a fresh revision, with no confirmation and no committed-state changes. |
| Rendered output | One output screen shows narration with action evidence available in collapsible sections. |
| Locking/correction | `commit_turn` is the sole lock transition. A committed turn is immutable, but post-commit narration may be corrected as display state without amending mechanics. |

