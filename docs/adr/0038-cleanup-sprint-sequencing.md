---
id: ADR-0038
status: proposed
date: 2026-12-09
requirement: REQ-0059
supersedes: null
superseded_by: null
---

# Behavior-preserving cleanup by independently verifiable work packages

## Context

REQ-0059 spans adjudication, mutation, narration, workflow orchestration and the
single SQLite store. The current tree has concrete cleanup targets: five parser
aliases in `app/intelligence/adjudication.py`; three service-registry and five
method aliases in `app/services/game_mutation_service.py`; separate two-stage
adjudication logic in `app/services/adjudication_pipeline.py` and
`app/intelligence/tools/narrate.py`; pervasive optional-attribute and generic
dictionary handling in those paths; a 1,789-line `repos.py`; and a 1,058-line
`TurnWorkflowService`. This is a cross-cutting convention and has several viable
cleanup strategies, so an ADR is required. PAT-ARCH-002, PAT-ARCH-018,
PAT-ARCH-022 and PAT-ARCH-023 constrain the refactor; accepted patterns are not
changed.

## Decision Drivers

| Dimension | Weight | Why it matters here |
|---|---|---|
| Simplicity / smallest-edit fit | High (3) | A solo part-time project should avoid a ground-up rewrite. |
| Reversibility | High (3) | File moves and compatibility removal must be easy to undo package by package. |
| Maintainability for one part-time person | High (3) | Oversized files and duplicate adjudication paths directly increase maintenance cost. |
| Reuse of existing patterns/dependencies | Medium (2) | The existing pipeline, Pydantic contracts and SQLite Protocol should be reused, not replaced. |
| Fun / learning value | Medium (2) | Focused extraction and typing provide useful learning without speculative architecture. |
| Performance / scalability | Low (1) | No measured scale requirement motivates a storage or concurrency redesign. |
| Security hardening | Low (1) | The requirement is cleanup, not production hardening. |
| Behavior preservation | High (3) | REQ-0059 requires preserving narration, mutations, audit and transaction semantics. |
| Independent verification | High (3) | The requested work packages need isolated review and rollback boundaries. |

## Considered Options

1. Phased behavior-first cleanup: lock tests, canonicalize aliases and
   adjudication, then introduce narrow types and extract cohesive helpers.
2. One-pass rewrite of the pipeline, mutation service, store and workflow behind
   new service boundaries.
3. Alias/dead-code-only cleanup; leave duplicated adjudication, duck typing and
   oversized classes as-is.

## Rubric Scoring

| Option | Simplicity 3 | Reversibility 3 | Maintainability 3 | Pattern reuse 2 | Fun 2 | Perf 1 | Security 1 | Behavior 3 | Verification 3 | Weighted Total |
|---|---|---|---|---|---|---|---|---|---|---|
| 1. Phased behavior-first cleanup | 4 — primarily moves and canonicalizes existing code | 5 — each package can land and revert alone | 5 — removes both duplicate paths and file hotspots | 5 — reuses PAT-ARCH-003/015/018/022/023 | 4 — adds typing and extraction without a new stack | 3 — no material runtime change | 3 — preserves sane defaults, no hardening scope | 4 — existing focused tests cover contracts and commit failures | 5 — natural testable boundaries exist in the named modules | **93** |
| 2. One-pass rewrite | 2 — changes all named systems together | 1 — coupled diff is expensive to diagnose or revert | 5 — could eventually improve cohesion | 3 — risks competing with accepted store/mutation patterns | 3 — broad redesign but high coordination burden | 3 — no requirement for performance gains | 3 — not a security task | 2 — transaction and fallback behavior move simultaneously | 2 — failures are hard to attribute | **54** |
| 3. Narrow alias cleanup | 5 — smallest immediate diff | 4 — safe local removals | 2 — duplicate stacks and 1K-line classes remain | 3 — cleans exports but leaves PAT-ARCH-023 duplication | 2 — limited scope for the sprint | 3 — no runtime change | 3 — no hardening scope | 5 — least behavior movement | 3 — packages are easy, but do not verify the full requirement | **73** |

## Decision Outcome

Choose option 1 (93 points). Execute in this order:

1. **Behavior locks and inventory:** extend focused existing tests for
   fallback metadata, error mapping, transaction counts and result shapes;
   confirm each alias/export is unreferenced before removal.
2. **Canonical adjudication:** make the existing `AdjudicationPipeline` the
   single two-stage path used by `/narrate` and post-commit workflow
   narration; share typed `AdjudicationState` assembly and preserve the
   PAT-ARCH-023 explicit, non-mutating, committed-input boundary.
3. **Mutation cleanup:** retain PAT-ARCH-018's one closed union and one typed
   registry; remove alternate registries and mutation-method aliases after
   call-site verification; replace broad exception translation with documented
   infrastructure/domain boundaries.
4. **Narrow collaboration types:** type constructor dependencies and store/tool
   access with existing or small purpose-built Protocols, removing
   `getattr`/dictionary compatibility branches only where callers prove the
   canonical method exists.
5. **Store extraction without API split:** extract pure row conversion,
   validation and SQL preparation helpers from `repos.py`, and place cohesive
   transaction helpers behind one `SqliteSessionStore`; retain one connection,
   one lock and the PAT-ARCH-002 `SessionStore` surface.
6. **Workflow extraction:** move display narration, display-state recording and
   pure result projection out of `TurnWorkflowService`; keep commit/draft
   orchestration and PAT-ARCH-020/021/022 ownership intact.
7. **Dead-code closure:** remove now-proven stray compatibility branches,
   aliases and obsolete helpers, with no frontend or feature additions.

Each package MUST run independently and must not change public response,
fallback, audit, atomicity or storage semantics. The trade-off is accepting
several smaller coordination edits instead of the shortest single rewrite.

## Consequences

- Positive: one adjudication implementation, explicit service boundaries,
  smaller review units and substantially smaller hotspot modules.
- Positive: accepted store, mutation and draft-commit ownership remain stable.
- Negative: temporary duplicate imports/helpers may exist between packages.
- Risk: alias removal may affect callers outside this repository; verify
  in-repo references plus exports before deleting.
- Risk: broad exception catches in narration currently fail soft while mutation
  and workflow catches translate failures. A package must prove its intended
  boundary behavior before narrowing exceptions.
- Risk: `repos.py` transaction extraction can accidentally split an atomic
  operation; transaction-count and rollback tests are mandatory.
- Risk: `/narrate last-turn` has retryable display persistence and admin-error
  behavior; consolidation must preserve those outcomes.

## Pattern Impact

Use PAT-ARCH-002, PAT-ARCH-003, PAT-ARCH-015, PAT-ARCH-018 and PAT-ARCH-022
without changing them. Use proposed PAT-ARCH-020, PAT-ARCH-021 and PAT-ARCH-023
as review constraints without promoting or mutating them. No new pattern is
needed: the cleanup does not introduce a reusable architecture beyond the
already-recorded boundaries.
