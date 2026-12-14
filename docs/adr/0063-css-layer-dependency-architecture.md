---
id: ADR-0063
status: accepted
date: 2026-12-14
requirement: REQ-0092
supersedes: null
superseded_by: null
---

# Enforce a four-layer CSS dependency architecture

## Context

The frontend is partly aligned with a token hierarchy, but its contracts disagree.
`frontend/src/index.css` declares seven layers while `base/primitive.css` and
`base/semantic.css` establish only the first two named layers; component and module
styles directly consume primitive tokens; CSS-module files are not imported by
frontend TypeScript; and `.github/agents/css-developer.agent.md` names obsolete
`tokens.css`, `primitives.css`, `motion.css`, and `responsive.css` paths. The
existing `style-audit.test.ts` also reads obsolete paths. This cross-cutting
convention needs one accepted shape and linter-backed regression evidence.

See `docs/requirements/LOG.md` (REQ-0092), PAT-ARCH-024, and proposed
PAT-ARCH-031.

## Decision Drivers

| Dimension | Weight | Why it matters here |
|---|---:|---|
| Simplicity / smallest-edit fit | 20 | The implementation already has viable style files; path churn would expand a tooling/docs change. |
| Reversibility | 15 | This is pre-launch styling architecture; a logical migration should not require broad renames. |
| Maintainability for one part-time person | 15 | Five overlapping layer names and stale tests/docs currently require re-deriving ownership. |
| Reuse of existing patterns/dependencies | 10 | Vitest, `tests/test_patterns.py`, and existing cascade layers can enforce the decision without a dependency. |
| Fun / learning value | 5 | A small CSS-module/cascade-layer exercise is useful, but must remain secondary. |
| Performance / scalability | 5 | No runtime scaling concern; avoid tooling or build complexity. |
| Security hardening | 5 | This is presentation/tooling work; only sane path and generated-file checks matter. |
| Hierarchy consistency | 15 | REQ-0092 requires ownership and one-way dependencies across all four named layers. |
| Workflow/sign-off enforcement | 10 | Existing PAT-ARCH-024 and workflow docs require proposed decisions to remain gated. |

## Considered Options

1. **Logical four-layer convergence in place:** keep existing file paths, assign all
   global foundation/control/component CSS to `components`, add module-owned
   `@layer modules` styles, and lint the dependency direction.
2. **Physical four-directory migration:** rename/move all CSS into new
   `primitives/`, `semantics/`, `components/`, and `modules/` trees.
3. **Status quo plus documentation:** document the current mixed layers and leave
   direct primitive use and orphaned modules unguarded.

## Rubric Scoring

Scores are 1–5; weighted total is `sum(score × weight) / 5`.

| Option | Simplicity (20) | Reversibility (15) | Maintainability (15) | Reuse (10) | Fun (5) | Performance (5) | Security (5) | Hierarchy (15) | Workflow (10) | Total |
|---|---|---|---|---|---|---|---|---|---|---:|
| 1. Converge in place | 4 — preserves `index.css`, base, component and module paths | 4 — no path rewrite is needed to pilot the contract | 5 — one DAG and named owners replace seven competing layers | 4 — reuses Vitest and the pattern linter | 3 — exercises modules/layers without a migration project | 5 — no runtime or dependency change | 5 — no new external boundary | 5 — directly encodes all four named layers | 5 — proposed pattern plus gated work packages match existing workflow | **89** |
| 2. Physical migration | 2 — moves every stylesheet and changes imports/tests | 3 — git moves are reversible but multiply integration points | 5 — final layout is explicit once completed | 2 — existing paths and tests must all be rewritten | 3 — broader migration adds little user value | 5 — no runtime cost | 5 — no security impact | 5 — directory names mirror the hierarchy | 5 — can remain proposed and package-gated | **74** |
| 3. Status quo | 5 — no CSS edit | 5 — fully reversible | 1 — stale path names and direct primitive consumers persist | 3 — uses current files only | 2 — no meaningful architectural learning | 5 — no runtime change | 5 — no new risk | 1 — does not establish layer ownership or dependency direction | 2 — docs alone cannot guard sign-off or regressions | **63** |

## Decision Outcome

Choose **Option 1**. The four logical owners are, in order: `primitives`,
`semantics`, `components`, `modules`. Existing files remain in place to minimize
churn: `index.css` remains the sole global entry point; `primitive.css` and
`semantic.css` retain their current paths; global base, layout, controls, modal,
and existing global component styles enter the `components` layer; CSS modules
belong to their importing feature and enter `modules`.

Dependencies point only leftward: primitives own literals and consume nothing;
semantics may consume primitives; components consume semantics, never primitives;
modules consume semantics and may inherit explicitly named global component
classes, but must not redefine component ownership or import other stylesheets.
Proposed semantic additions and the proposed pattern remain unaccepted until human
approval. This trades a perfectly literal directory taxonomy for a smaller,
reversible logical migration.

## Consequences

- Positive: one dependency contract, one import owner, and executable checks can
  cover current and future CSS without a package or build-system change.
- Positive: orphaned modules, stale audit paths, and direct primitive use become
  visible in focused frontend tests before migration.
- Negative: base/control/layout files physically remain under `styles/base/`
  although they participate in the `components` layer.
- Follow-up: use three independent, test-first work packages: CSS migration,
  lint/tooling, then workflow/documentation. No package may implement another
  package's product or policy changes.
- Risk: semantic gaps may tempt direct primitive exceptions; exceptions require a
  proposed semantic change and explicit human acceptance rather than a linter
  bypass.

## Pattern Impact

Creates PAT-ARCH-031, `proposed`. No accepted pattern is changed or superseded.
