---
id: ADR-0052
status: accepted
date: 2026-12-12
requirement: REQ-0075
supersedes: null
superseded_by: null
---

# Trustworthy, dependency-ordered audit remediation

## Context

REQ-0075 requires a plan, not source changes. The current audit is not yet a
trustworthy defect inventory: it counts `venv-dnd-server`, `mutants`, caches and
generated output (for example 1,221 Python cycles and 2,774-line TypeScript
counts beside real project files), reports `dependency-cruiser` cruising zero
modules, Biome cannot read its v1.9.4 config under CLI 2.6.11, Wallace crashes,
and stylelint/JSPCD inspect virtualenv or mutant copies. Genuine-looking
signals still need scoped confirmation, including the `frontend/src/lib/character.ts`
↔ `types.ts` cycle, project CSS findings, and concentrated Radon/Ruff findings
in turn, action-economy and inference paths. This cross-cutting sequence has
several viable approaches and must preserve behavior.

## Decision Drivers

| Dimension | Weight | Why it matters here |
|---|---:|---|
| Simplicity / smallest-edit fit | 3 | The project is solo and part-time; each package must address one evidence-backed seam. |
| Reversibility | 3 | Audit and cleanup changes must be separately reviewable and revertible. |
| Maintainability for one part-time person | 3 | The audit names import ownership and concentrated complexity hotspots. |
| Reuse of patterns/dependencies | 2 | PAT-SPEC-001, PAT-ARCH-025/026 and existing focused tests/lint commands should be reused. |
| Fun / learning value | 2 | Small structural extractions and tool calibration are useful without a rewrite. |
| Performance / scalability | 1 | No measured scale requirement appears in the audit or requirement. |
| Security hardening | 1 | REQ-0075 excludes broad productionization. |
| Diagnostic trustworthiness | 3 | Generated artifacts currently dominate counts and some tools do not run validly. |
| Behavior preservation | 3 | Refactors cover active turn, action and inference behavior. |
| Independent verification | 3 | Later packages need explicit, attributable acceptance and regression gates. |

## Considered Options

1. **Scoped baseline, then independently verified defect packages:** first make
   the audit reproducible on repo-owned inputs, classify findings, and then
   remediate in dependency order.
2. **One coordinated cleanup:** repair tools and all reported backend, frontend
   and CSS findings in one source-changing wave.
3. **Status quo plus opportunistic fixes:** retain the broad audit and let later
   requirements choose whichever findings look relevant.

## Rubric Scoring

Scores are 1–5; weighted total is normalized to 100.

| Option | Simplicity 3 | Reversibility 3 | Maintainability 3 | Reuse 2 | Fun 2 | Perf 1 | Security 1 | Diagnostic trust 3 | Behavior 3 | Independent gates 3 | Weighted Total |
|---|---|---|---|---|---|---|---|---|---|---|---:|
| 1. Scoped baseline and packages | 5: one narrow concern per package | 5: each package can revert alone | 5: boundary and hotspot cleanup is explicit | 5: uses existing patterns and checks | 4: focused structural work has learning value | 3: no runtime redesign | 3: no hardening scope | 5: excludes generated copies before classification | 5: characterization precedes movement | 5: every package has a local gate | **95** |
| 2. One coordinated cleanup | 1: couples tool, Python, TS and CSS changes | 1: failures are hard to isolate or revert | 4: could reduce hotspots eventually | 2: risks bypassing existing ownership boundaries | 3: broad learning but high coordination | 3: no runtime objective | 3: no hardening scope | 2: source findings may be mixed with noise | 2: moves active behavior simultaneously | 1: attribution is weak | **41** |
| 3. Status quo | 5: no coordinated plan or edits | 5: leaves code untouched | 1: confirmed hotspots remain unsequenced | 3: can reuse later but does not do so now | 1: no focused learning plan | 3: unchanged | 3: unchanged | 1: known contamination remains | 5: no behavior movement | 1: no complete acceptance gates | **57** |

## Decision Outcome

Choose **option 1 (95/100)**. The trade-off is a longer series of small planning
and implementation packages rather than a faster single sweep.

Execute later work packages in this order:

| Package | Dependency and outcome | Acceptance / regression evidence |
|---|---|---|
| WP-1 Audit baseline | Configure one explicit repo-owned scope excluding `venv*`, `mutants`, caches, build output and reports; repair tool/version/glob configuration; rerun all listed analyzers to produce a confirmed-vs-noise inventory. Dependency: everything else relies on this baseline. | Checked scope list has no generated path; every tool either exits successfully or records a specific documented exception; zero/failure-to-scan results are rejected. |
| WP-2 Backend dependency direction | Use the confirmed graph to remove only genuine Python cycles and inverted service/schema/domain edges, following PAT-ARCH-025/026 and existing architecture owners. Dependency: stable ownership precedes hotspot extraction. | Acyclic scoped import check; focused affected tests; Ruff and Python type/tests relevant to touched modules pass. |
| WP-3 Core Python complexity | Characterize and extract cohesive helpers in only confirmed turn, action-economy and inference hotspots; preserve orchestrator, persistence and stream semantics. Dependency: WP-2. | Focused outcome, error, atomicity and streaming characterization tests; complexity no worse for touched interfaces and improved at named hotspots; Ruff/type/test gates pass. |
| WP-4 Frontend cycle and ownership | Break the confirmed Madge cycle and any baseline-confirmed TS type-ownership issue with the smallest type move or type-only edge. Dependency: scoped graph and stable backend API contracts. | Madge cycle count does not increase; focused character/API tests and TypeScript check/build pass. |
| WP-5 CSS defects | Fix only confirmed project selectors: specificity, descending-specificity ordering and `!important` overrides, while separating intentional accessibility/motion rules. Dependency: trustworthy CSS scope. | Stylelint passes on project CSS; focused UI snapshots/interactions plus frontend tests/build pass; no unrelated style redesign. |
| WP-6 Audit closure | Make the scoped audit commands reproducible in the normal project toolchain and document any unsupported check; no broad modernization. Dependency: prior packages provide the final clean baseline. | Scoped audit completes, exclusions are asserted, findings classification is checked in, and standard lint/type/build gates pass. |

Planning is documentation-only. Each source-changing WP must use PAT-SPEC-001:
inventory the named invariant and add characterization/structural checks before
removing or moving behavior. Public contracts, transaction/stream behavior,
fallback metadata and current rendering must remain unchanged.

## Consequences

- Positive: generated artifacts stop masquerading as repository debt, and each
  genuine cleanup has an attributable verification boundary.
- Positive: no dependency, framework, production-hardening or compatibility
  program is introduced.
- Negative: the first package may invalidate or substantially reduce findings
  from the current report, so no package should pre-commit exact fix counts.
- Risk: Python package re-exports and frontend type-only edges may be valid graph
  noise; WP-1/WP-2 must distinguish runtime cycles from static representation.
- Follow-up: broad tools and low-confidence orphan/duplication findings remain
  out of scope unless a later scoped result identifies a concrete owned defect.

## Pattern Impact

Uses accepted PAT-SPEC-001 and proposed PAT-ARCH-025/PAT-ARCH-026 without
changing their semantics. No new or superseding pattern is needed.
