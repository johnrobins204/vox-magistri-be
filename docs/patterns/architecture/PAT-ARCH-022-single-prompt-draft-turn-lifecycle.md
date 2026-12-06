---
id: PAT-ARCH-022
category: architecture
status: accepted
supersedes: null
superseded_by: null
---

# Server-owned single-prompt draft turn lifecycle

## Problem

An immediate turn form obscures gameplay behind action-specific controls, while
committing tool effects before the player finalizes a declaration makes the
display, mechanics and persisted turn state drift.

## Context

Apply to the core Game Table path when a player is composing, previewing and
committing a turn. Do not use this for a committed turn's rendered message
corrections, or for non-turn reference browsing. PAT-ARCH-020 remains responsible
for commit-time tool dispatch and PAT-ARCH-021 remains responsible for action
economy; this pattern owns draft lifetime and the visibility of the commit
boundary.

## Solution

- Present exactly one prompt composer and one narrative output in the gameplay
  workspace. Do not add a parallel player-turn form or a second visible chat
  workspace for the same turn.
- A server-owned `TurnDraftService` owns a closed, revision-bearing draft on the
  session. The workflow exposes `start_turn`, draft update/tool preview,
  `cancel_turn`/restart and one explicit `commit_turn` action.
- First prompt submission creates or resumes the server draft. Players may edit
  the prompt and the complete normalized ordered plan, subject to closed-schema
  and tool validation; identity, revision, state and derived validation remain
  server-owned.
- Preview and guidance call read-only behavior and MUST NOT spend, damage,
  advance or persist game effects. Dice samples may be displayed during preview,
  but MUST be disposable and MUST never become authoritative commit input.
- Commit reloads the draft, checks revision/state/locks, validates the complete
  plan, and delegates execution to PAT-ARCH-020/PAT-ARCH-021.
- A single SessionStore method atomically persists the immutable committed-turn
  document, coupled character/encounter/economy changes and audit evidence and
  removes or marks the draft committed. Use a PAT-ARCH-008 additive migration for
  the nullable session-owned draft.
- Provide no in-place committed-turn edit method. Narration and other rendered
  output are produced after commit and remain display state governed separately
  by existing message patterns.
- `commit_turn` is the sole lock transition. Cancel tombstones the draft without
  confirmation; restart creates a fresh revision immediately.
- Keep cancel/restart reachable from the same accessible composer controls even
  when preview or workflow errors occur.

## Consequences

- The server, not React memory, is authoritative for unfinished drafts and
  commit races; a draft survives page reload.
- Adding the lifecycle requires one draft document, one service and one atomic
  store transaction, but avoids command-specific public routes.
- Preview rolls are explicitly sample-only; any future use of a preview roll as
  committed input requires another architecture decision.
- Draft field validation must not be inferred from the prior
  `TurnDeclarationReq`.

## Examples

Introduced by ADR-0034/REQ-0052. `frontend/src/components/PlayerTurnPanel.tsx`
and the immediate POST flow in `app/services/turn_workflow_service.py` are the
existing anti-pattern this replacement removes.

