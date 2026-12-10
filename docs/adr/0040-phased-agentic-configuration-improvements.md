---
id: ADR-0040
status: accepted
date: 2026-12-09
requirement: REQ-0061
supersedes: null
superseded_by: null
---

# Phased, evidence-backed agent configuration consolidation

## Context

REQ-0061 requires improvements across verification, configuration ownership,
scoped frontend/backend guidance, permissions and evaluation. The current gate
in `scripts/gate.sh` runs Python checks only, while CI runs a frontend build but
not Vitest; `frontend/package.json` exposes a non-linting `lint` script despite
many existing frontend tests. The always-on instructions and role files repeat
the same backlog policy, every role pins one of two models, and only Python
test/tool paths currently have scoped instructions. This is a cross-cutting
convention change with multiple viable rollout orders, so an ADR is required.

## Decision Drivers

| Dimension | Weight | Why it matters here |
|---|---:|---|
| Simplicity / smallest-edit fit | 3 | The charter prioritizes bounded edits for a solo, part-time project. |
| Reversibility | 3 | Instruction and role configuration must be cheap to unwind after a trial. |
| Maintainability for one part-time person | 3 | One owner per rule is required to prevent the observed stale/contradictory copies. |
| Reuse of existing patterns/dependencies | 2 | pytest, Vitest, the gate and CI already provide the needed verification mechanisms. |
| Fun / learning value | 2 | Small, measured configuration experiments retain the project's learning value. |
| Performance / scalability | 1 | Runtime scale is irrelevant; only agent context and check cost matter. |
| Security hardening beyond sane defaults | 1 | Boundaries matter, but production controls are explicitly outside this requirement. |
| Verification correctness | 3 | A green gate currently omits existing Vitest coverage. |
| Drift and context reduction | 3 | Repeated policy, stale commands and pinned models are concrete failures. |
| Scope and permission clarity | 3 | Roles named read-only currently retain executable tools where that contradicts the role. |
| Evidence before infrastructure | 2 | REQ-0061 permits deferring P3/P4 and calls for evidence-based evaluation. |

## Considered Options

1. Phased consolidation: fix P0, consolidate P1, add the frontend scope in P2,
   then trial-gate P3/P4 infrastructure and changes.
2. Implement the entire report in one rollout, including platform security
   controls and a full evaluation framework.
3. Correct only the executable P0 gate gaps and retain the current P1-P4
   configuration model.

## Rubric Scoring

Scores are 1 (poor) to 5 (strong); weighted total is score times weight.

| Option | Simplicity 3 | Reversibility 3 | Maintainability 3 | Reuse 2 | Fun 2 | Perf 1 | Security 1 | Verification 3 | Drift 3 | Boundaries 3 | Evidence 2 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---:|
| 1. Phased consolidation | 5 — packages can align `gate.sh`/CI and then edit named instruction files | 5 — each priority is independently reviewable and P3/P4 trials can be stopped | 5 — introduces one owner plus scoped files instead of repeated prose | 5 — uses current pytest, Vitest, CI, `tests/test_patterns.py` and package scripts | 4 — supports focused workflow experiments without framework work | 5 — defers expensive infrastructure until measured | 3 — sane role narrowing is in scope without production assumptions | 5 — existing frontend tests enter the common acceptance path | 5 — removes duplicated policy and stale command/model choices | 4 — starts with frontmatter/tool contracts; platform controls remain conditional | 5 — permits an 8–15 task trial before infrastructure expansion | **123** |
| 2. Full rollout now | 1 — simultaneously changes gates, prose, roles, permissions and evaluation infrastructure | 2 — coupled files and platform controls make rollback broad | 3 — may end in one architecture, but hidden copy/format errors are hard to isolate | 3 — uses existing checks but adds infrastructure not demanded by a concrete need | 4 — broad learning opportunity, though REQ-0061 limits speculative work | 2 — full repeated trials and controls add context and check cost | 5 — most complete boundary implementation | 5 — includes all gate corrections | 5 — targets all duplication | 5 — can technically narrow every role | 4 — evaluation exists immediately, but before proving need | **92** |
| 3. P0-only status quo | 5 — only changes gate/CI/package evidence commands | 5 — smallest reversible patch | 2 — leaves repeated rules and role drift in place | 4 — reuses the current gate and package stack | 2 — little workflow learning after the initial fix | 5 — no added evaluation cost | 2 — does not address misleading read-only roles or control boundaries | 5 — corrects the known false-green frontend gate | 1 — `coworking.agent.md`, `spec-writer.agent.md` and scoped docs remain duplicated or contradictory | 1 — current role tool sets remain broad, including execute for the reviewer | 1 — no configuration evaluation is introduced | **78** |

## Decision Outcome

Choose option 1 (123 points): implement one small, reversible package at a time,
ordered P0, P1, P2, then P3/P4 only when a concrete need or lightweight trial
justifies it.

- P0 must align local and CI verification on the same Python paths and add the
  existing Vitest command; the frontend `lint` command must either become real
  or be removed rather than report false success.
- P1 must choose `.github/copilot-instructions.md` as the canonical repo-wide
  instruction source, retain `AGENTS.md` as a pointer, remove repeated normative
  copies, resolve known role contradictions and remove default model pins.
- P2 must add frontend-scoped guidance now; backend scope remains conditional on
  measured root-file growth or demonstrated context benefit.
- P3 may narrow role tools and add technical boundaries, but must not introduce
  production credentials, network policy or supply-chain infrastructure without
  a concrete repository risk and human approval.
- P4 should preserve an 8–15-task golden suite as the lightweight evaluation
  target, run on fresh worktrees/copies, and compare one configuration change at
  a time; result recording need not begin with a new service or external store.

The traded-away benefit is immediate comprehensive security/evaluation tooling.
That is deliberate: the report's own P3/P4 guidance and this repository's hobby
charter favor evidence over broad infrastructure.

## Consequences

- Positive: “gate green” will describe both Python and frontend verification.
- Positive: configuration has an explicit owner and context is delivered near
  the files it governs.
- Positive: every deferred item has a concrete activation condition.
- Negative: full tool-boundary and evaluation coverage remains incomplete until
  the P3/P4 trials demonstrate a worthwhile, supportable increment.
- Follow-up: the spec should use PAT-ARCH-024 and PAT-SPEC-001's narrow,
  mechanically checkable regression approach; it must not restate this ADR.

## Pattern Impact

Create PAT-ARCH-024, **accepted**: canonical repository guidance, scoped
subsystem guidance, and executable verification are separate layers. No accepted
pattern is changed or superseded. Existing accepted PAT-ARCH-005, PAT-ARCH-013,
PAT-ARCH-018 and PAT-ARCH-022 remain governing for their subsystem behavior.
