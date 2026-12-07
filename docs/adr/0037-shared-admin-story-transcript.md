---
id: ADR-0037
status: proposed
date: 2026-12-06
requirement: REQ-0055
supersedes: null
superseded_by: null
---

# Shared Admin and Story Transcript Views

## Context

[REQ-0055](../requirements/LOG.md#req-0055) separates admin process from canon
story without creating another conversation history. Today one
`SessionStore`/`messages` table serves both REST and WS (PAT-ARCH-001), and
`NarrativeLog` filters that one list locally by `meta.kind`. `PAT-ARCH-013`
still classifies `/attack` and `/roll` as narrative, while
`TurnWorkflowService.commit_draft` atomically persists the committed turn and
then automatically creates a declaration plus narration. `committed_turns` is
durable receipt data, but it is not yet an admin transcript receipt.

**Triggers:** multiple viable projection designs; the commit/display transaction
boundary is hard to reverse; this changes cross-cutting message classification
and refines proposed PAT-ARCH-020/021/023.

## Decision Drivers

Scores are 1–5; total is `sum(weight × score / 5)`.

| Dimension | Weight | Why it matters here |
|---|---:|---|
| Simplicity / smallest edit | 15 | Reuse the existing session history and single composer. |
| Reversibility | 10 | The feature is UX and classification-heavy and should not fork storage. |
| Maintainability | 10 | One part-time developer must not maintain parallel transcript rules. |
| Existing patterns/dependencies | 8 | PAT-ARCH-001/003/005/013/022 already cover most primitives. |
| Fun / learning | 4 | Explicit interview and receipt states are bounded UI learning. |
| Performance / scalability | 2 | Current session lists are already materialized in memory. |
| Security beyond sane defaults | 2 | Existing local-token boundary remains unchanged. |
| Shared-store fidelity | 18 | Admin and Story MUST be views, not independent histories. |
| Atomic receipt integrity | 18 | State and the durable mechanical receipt must succeed together. |
| Transcript correctness | 13 | Story must exclude OOC/mechanics; narration must be explicit and post-commit. |

## Considered Options

1. **Client projections over one store, with receipt and interview rows.**
   Keep the existing unfiltered session snapshot, render Admin and Story as
   client views of server-owned `meta.kind`, extend the current draft workflow
   for an admin interview, and create the receipt in the `commit_turn`
   transaction. Commit returns without invoking narration; `/narrate last-turn`
   explicitly narrates the latest committed result.
2. **Server-filtered projections over the one store.** Add Admin and Story
   collection endpoints/models (plus WS projection events), keep the same
   receipt/commit split, and let the frontend request each projection. Storage
   is still shared, but transcript filtering becomes a transport concern.
3. **Status quo / mixed output.** Keep the current mixed `NarrativeLog`,
   automatic commit narration and tool-based narrative classification.

## Rubric Scoring

| Dimension | Option 1 | Option 2 | Option 3 |
|---|---|---|---|
| Simplicity 15 | 4 — `App`/`NarrativeLog` already receive one message list; only adds views and commit behavior | 2 — PAT-ARCH-005 needs new response models, snapshot fields and WS semantics | 5 — no edit |
| Reversibility 10 | 4 — additive metadata/receipt rows and one transaction extension | 3 — new transport contracts are checked in and harder to remove | 5 — no change to reverse |
| Maintainability 10 | 5 — one server classification rule and one canonical list | 3 — store is shared but Admin/Story filtering can drift between routes and WS | 2 — `NarrativeLog` and commit display remain coupled |
| Existing patterns 8 | 4 — reuses PAT-ARCH-001/003/005/022, but PAT-ARCH-013 needs one accepted-rule amendment | 4 — shares storage but expands PAT-ARCH-005 without a need shown here | 3 — reuses today’s paths but conflicts with the receipt/narration rules |
| Fun 4 | 4 — bounded interview/view state | 3 — more contract work than domain work | 1 — no new workflow |
| Performance 2 | 5 — filters the already-loaded list with no extra fetch | 3 — may fetch or serialize the same transcript twice | 5 — current one-list path |
| Security 2 | 4 — client filtering is cosmetic; server classification remains authoritative | 4 — server filters add no meaningful protection in the local-token model | 4 — existing boundary is unchanged |
| Shared-store 18 | 5 — one `SessionStore` snapshot is the source for both tabs | 5 — separate projections still read one store | 3 — one store exists, but it has no explicit shared-view contract |
| Atomic receipt 18 | 5 — `commit_turn` writes state plus `meta.kind=admin` receipt in one transaction | 5 — same atomic-store design can back both endpoints | 1 — current receipt exists in `committed_turns`, but commit then performs non-atomic display writes |
| Transcript correctness 13 | 5 — server kinds separate OOC/interview/receipt from openings/intent/explicit narration | 5 — identical domain rule, duplicated only at transport projection points | 1 — `/roll`/`/attack` are currently narrative and commit auto-narrates |

| Option | Weighted total |
|---|---:|
| 1 | **92.2** |
| 2 | 78.6 |
| 3 | 55.2 — disqualified for violating explicit MUST rules |

## Decision Outcome

Choose option 1. Keep one canonical ordered message history and use React tabs
as projections: Admin shows OOC, interview, tools, lookups, atomic receipts and
recoverable errors; Story shows only canon openings, locked player intent and
explicit narration. Switching tabs preserves the same mounted draft/interview
state because the composer is session-scoped, not per-view.

Turn start/update/preview remains read-only and records the DM interview as
admin transcript data in the existing session store. `commit_turn` validates all
mechanics and atomically persists authoritative state, immutable turn evidence,
draft terminalization and one admin receipt. The commit writes no narration
message and no narration model call. A later `/narrate last-turn` reads the
latest committed receipt/turn plus bounded PAT-ARCH-003 story context and
creates only a narrative display message. Failed explicit narration is an
admin recovery event, not a mechanical rollback.

Normal admin submission never invokes PAT-ARCH-018 mutation or PAT-ARCH-021;
the PAT-ARCH-022 commit boundary remains the sole turn-state lock. Trade-off:
server-side filtering is deferred, so the client receives both views' rows,
but this is already the current API and avoids a new contract pair.

## Consequences

- Positive: no second history, no extra dependency, and commit correctness is
  decoupled from model display success.
- Positive: the existing `/narrate` pipeline can be extended with a bounded
  committed-turn reference instead of inventing another narrator transport.
- Negative: `commit_turn` must be refactored to persist the receipt atomically,
  and current commit callers/tests that expect automatic narration must change.
- Follow-up: PAT-ARCH-013 classification and `NARRATIVE_TOOLS` need coordinated
  tests before implementation; no production-hardening work is included.

## Pattern Impact

- Uses accepted PAT-ARCH-001, PAT-ARCH-003, PAT-ARCH-005, PAT-ARCH-012,
  PAT-ARCH-018 and PAT-ARCH-022.
- Refines proposed PAT-ARCH-020: interview routing is admin-only, commit-time
  output is a receipt, and narration is a separate explicit request.
- Refines proposed PAT-ARCH-021: mechanics and receipt persist together; it
  owns no narration trigger.
- Refines proposed PAT-ARCH-023: the narrator consumes only committed turn data
  plus bounded canon context on an explicit post-commit invocation.
- **Human sign-off required:** amend accepted PAT-ARCH-013 so only explicit
  narration and declared narrative rows (`opening`, final player intent) are
  `narrative`; plain chat, interview, lookup/tool mechanics, receipts and errors
  are `admin`. No accepted pattern file is changed by this proposal.
