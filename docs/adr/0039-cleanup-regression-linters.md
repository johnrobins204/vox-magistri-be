---
id: ADR-0039
status: proposed
date: 2026-12-09
requirement: REQ-0060
supersedes: null
superseded_by: null
---

# Targeted regression linters before cleanup

## Context

REQ-0060 amends ADR-0038 / SPEC-0047 by requiring executable cleanup
guardrails before WP-2 through WP-7. The current repository has a centralized
pattern-linter convention in `tests/test_patterns.py`, existing narrow AST/text
cleanup checks in `tests/test_adjudication_cleanup.py` and
`tests/test_prompt_cleanup.py`, and characterization tests for adjudication,
mutation and turn behavior. The named hotspots are concrete: 1,834 lines in
`app/services/repos.py`, 1,118 in `app/services/turn_workflow_service.py`,
five parser aliases plus one state alias in `app/intelligence/adjudication.py`,
and string/type registry duplication plus export aliases in
`app/services/game_mutation_service.py`. This adds a cross-cutting test
convention, and multiple enforcement designs are viable, so an ADR is required.

## Decision Drivers

| Dimension | Weight | Why it matters here |
|---|---:|---|
| Simplicity / smallest-edit fit | 3 | WP-1 should add guards without redesigning cleanup targets. |
| Reversibility | 3 | Guards must be adjustable package-by-package as intended duplicates disappear. |
| Maintainability for one part-time person | 3 | A single discoverable linter convention limits future re-derivation. |
| Reuse of existing patterns/dependencies | 2 | `test_patterns.py`, AST and pytest are already in the stack. |
| Fun / learning value | 2 | Precise AST checks are useful without introducing a lint dependency. |
| Performance / scalability | 1 | Offline repository checks have no runtime or scale requirement. |
| Security hardening | 1 | This is cleanup correctness, not production hardening. |
| Regression coverage | 3 | Every REQ-0060 invariant needs an explicit pre-cleanup guard. |
| Rule precision | 3 | REQ-0060 forbids broad brittle bans where a narrow check or behavior test fits. |

## Considered Options

1. Hybrid pattern-backed linters: narrow AST/text checks for structural rules,
   characterization tests for behavior, implemented or inventoried in WP-1.
2. Put all cleanup assertions into the behavioral test for each feature.
3. Add broad repository-wide token, attribute, and line-count bans.
4. Rely on current characterization tests and repository review.

## Rubric Scoring

Scores are 1 (poor) to 5 (strong); weighted total is the score times weight.

| Option | Simplicity 3 | Reversibility 3 | Maintainability 3 | Existing stack 2 | Fun 2 | Perf 1 | Security 1 | Coverage 3 | Precision 3 | Weighted total |
|---|---|---|---|---|---|---|---|---|---:|
| 1. Hybrid targeted guards | 4 — extends `test_patterns.py` and existing pytest tests | 5 — inventories can narrow per WP | 5 — one convention covers all cleanup guards | 5 — uses existing stdlib AST and pytest | 4 — focuses on useful structural analysis | 5 — runs only in tests | 3 — no hardening scope added | 5 — covers exports, registries, types, access, dead code and decomposition | 5 — selects AST, exact text or behavior per invariant | **98** |
| 2. Feature-local assertions | 4 — adds tests beside existing behavior | 4 — each package owns its tests | 3 — rules are dispersed across adjudication, mutation and workflow suites | 4 — reuses current files and pytest | 3 — useful but repetitive | 5 — test-only | 3 — no hardening scope added | 4 — all behavior can be covered, but structural ownership is fragmented | 4 — local tests can still be narrow | **79** |
| 3. Broad blanket bans | 3 — simple token and size assertions | 2 — every legitimate exception requires weakening the rule | 2 — encourages allowlists in unrelated tests | 4 — needs only AST/text facilities | 2 — low-value false-positive tuning | 4 — repo scans remain small but broad | 3 — no hardening scope added | 4 — catches many regressions | 1 — explicitly conflicts with REQ-0060's brittleness constraint | **55** |
| 4. Status quo review/tests | 5 — no new test work | 5 — no guardrails to unwind | 1 — depends on recurring manual inspection | 5 — already present | 2 — adds no new mechanism | 5 — no test cost | 3 — no hardening scope added | 1 — no current check for duplicate registries, flexible contracts, internals or size | 3 — behavior tests are precise but incomplete | **67** |

## Decision Outcome

Choose option 1 (98 points). WP-1 of ADR-0038 / SPEC-0047 must add a reviewable
inventory and permanent narrow guards before production cleanup:

- exact AST/text checks for canonical exports and one registry;
- annotation/member checks at the named collaborator boundaries, not bans on all
  `dict`, `Any`, or `object` in the repository;
- import and private-attribute checks limited to display/adjudication ownership
  surfaces, retaining characterization tests for retry and fail-soft behavior;
- explicit file/symbol inventories for proven dead code;
- meaningful ownership checks plus per-file size ceilings derived from the
  decomposition, rather than a repository-wide arbitrary line limit.

The trade-off is more WP-1 test work and occasional guard updates when a package
intentionally changes an owned surface. Those edits replace blanket lints and
manual review, which are either too brittle or incomplete.

## Consequences

- Positive: cleanup can detect structural regressions before and after removal,
  while behavior remains locked by focused pytest cases.
- Positive: no runtime dependency or production-hardening work is introduced.
- Negative: each mechanically checkable invariant must name its target and
  allowed exceptions explicitly.
- Follow-up: add the concrete linters and any exact characterization additions
  to SPEC-0047 WP-1 before WP-2; list persistent pattern rules in the INDEX only
  when the check exists.

## Pattern Impact

Create `PAT-SPEC-001`, **proposed**: cleanup guardrails are installed before
refactoring and use the narrowest AST/text mechanism, with characterization
tests for behavior. No accepted pattern is changed or superseded. ADR-0038 and
the accepted PAT-ARCH-002/018/022 boundaries remain governing constraints.
