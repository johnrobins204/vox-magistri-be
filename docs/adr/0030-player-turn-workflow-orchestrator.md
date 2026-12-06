---
id: ADR-0030
status: proposed
date: 2026-12-05
requirement: REQ-0047
supersedes: null
superseded_by: null
---

# Player Turn Workflow Orchestrator

## Context
REQ-0047 (`docs/requirements/LOG.md`) asks for a free-chat tab plus a complete
player-turn UX: the client needs one place that classifies what a player is
doing (free talk vs. an in-turn action) and routes it to the right existing
primitive, without duplicating dice/attack/mutation/narration logic that
already exists per PAT-ARCH-004, PAT-ARCH-016 and PAT-ARCH-018. Applicable
patterns: PAT-ARCH-003/004 (tool + chat pipeline), PAT-ARCH-013 (server-owned
message kind), PAT-ARCH-016 (stable playboard zones), PAT-ARCH-018 (typed
mutations), ADR-0017 (free-chat side pipeline).

## Decision Drivers
Weights from `docs/constraints.md` (solo hobby project: smallest edit, no
speculative abstraction).

| Dimension | Weight | Why it matters here |
|---|---|---|
| Reuse existing primitives | 3 | `/roll`, `/attack`, mutation endpoint (ADR-0027) and narration (ADR-0017) already cover the mechanics; REQ-0047 is a UX/orchestration gap, not a new mechanic. |
| Smallest edit / no scope creep | 3 | Charter forbids speculative abstraction; a new orchestration layer must not re-implement what tools/mutations already do. |
| Server-owned classification | 2 | PAT-ARCH-013 precedent: classification of player intent must not live client-side as string matching (mirrors the `kind` precedent). |
| Testability | 1 | Orchestration logic must be unit-testable without Ollama (project tests run without network). |

## Considered Options
1. **Backend `TurnWorkflowService`**: a thin service that classifies an
   incoming player action (free chat vs. turn action), dispatches to the
   existing tool dispatcher / mutation endpoint / encounter-transition logic,
   and returns a uniform result; free-chat tab reuses the ADR-0017 pipeline
   unchanged.
2. **Client-side orchestration**: the frontend decides what kind of action is
   happening (tab context, button pressed) and calls the already-existing
   REST/WS endpoints directly with no new backend concept.
3. **Do nothing / status quo**: ship the free-chat tab as a thin wrapper
   around `/narrate`-style chat only, and leave turn-action UX as manual
   slash-command entry.

## Rubric Scoring
| Option | Reuse existing primitives (3) | Smallest edit (3) | Server-owned classification (2) | Testability (1) | Weighted Total |
|---|---|---|---|---|---|
| 1. Backend `TurnWorkflowService` | 3 — calls existing `/roll`, `/attack`, mutation, narration, encounter-transition code paths with no duplication | 2 — one new thin service module, no new storage or protocol | 3 — classification lives server-side, mirroring PAT-ARCH-013's `kind` precedent | 3 — pure dispatch logic, unit-testable like existing `tool_handler.py` | 3×3+3×2+2×3+1×3 = 24 |
| 2. Client-side orchestration | 1 — risks re-deriving classification rules in the frontend, duplicating server intent logic | 1 — spreads turn-workflow logic across `frontend/src/lib/` with no single owner | 1 — violates PAT-ARCH-013 precedent (server-owned classification) | 2 — harder to test without a browser harness | 1×3+1×3+1×2+2×1 = 10 |
| 3. Do nothing | 1 — leaves REQ-0047's "complete player turn UX" half of the requirement unmet | 3 — zero new code | 1 — no classification exists | 1 — nothing new to test | 1×3+3×3+1×2+1×1 = 15 |

## Decision Outcome
Option 1 wins on the weighted rubric (24 vs. 15 vs. 10): a backend
`TurnWorkflowService` orchestrates player turns by classifying the incoming
action server-side and dispatching to the existing deterministic `/roll` and
`/attack` tools, the existing encounter-transition logic, and the existing
typed mutation/narration primitives (ADR-0027, ADR-0017) — it adds no new
mechanic, no new storage, and no new LLM entry point. The free-chat tab is not
a new pipeline; it reuses the existing ADR-0017 side-chat pipeline verbatim.
Traded away: client-side flexibility to classify intent locally (would have
been less code short-term but duplicates server authority and is harder to
keep consistent with `meta.kind`).

## Consequences
- Positive: one place to extend player-turn classification later; no
  duplicated dice/attack/mutation logic; free-chat tab ships with zero new
  LLM pipeline risk.
- Negative: adds one new service module and its wiring through
  `app/services/build_services.py` and `app/deps.py` (service-locator
  pattern, no new DI framework).
- Scope boundary: this decision establishes transport-independent turn
  orchestration and reuses current `roll`/`attack` mechanics. It does not
  implement a complete 5e action economy. A future rules-state requirement
  must add server-owned budgets and validation for movement, action,
  bonus-action, reaction, resources, checks/saves, and compound actions.
- Follow-up work or risks accepted: exact classification rules (what counts
  as a "turn action" vs. "free chat") are left to the spec/work-package
  stage; this ADR fixes the architecture, not the rule set.

## Pattern Impact
Creates `docs/patterns/architecture/PAT-ARCH-020-player-turn-workflow.md` at
`status: proposed` (no existing pattern covers turn-level orchestration). No
`accepted` pattern is mutated; no human sign-off required at this stage.
