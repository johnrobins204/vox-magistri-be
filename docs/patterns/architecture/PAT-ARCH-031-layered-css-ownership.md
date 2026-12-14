---
id: PAT-ARCH-031
category: architecture
status: accepted
supersedes: null
superseded_by: null
---

# Four-layer CSS ownership and dependency direction

## Problem

CSS foundation files, reusable UI, feature styles, agent guidance, and regression
tests can assign the same visual decision to different owners, allowing direct
primitive use and accidental cascade leakage.

## Context

Apply to frontend styling and to tooling or agent instructions that describe the
frontend CSS architecture. Do not apply this pattern to backend presentation
contracts or add a new CSS framework.

## Solution

Use exactly four logical layers in order: `primitives`, `semantics`,
`components`, `modules`.

- Primitives define raw colors, dimensions, type, motion, opacity, stroke and
  stacking values; they consume no other CSS layer.
- Semantics expose purpose-named roles by consuming primitives only; they contain
  no feature selectors or declarations owned by components/modules.
- Components own global reset/base behavior, application layout, reusable
  controls/modals, and shared component selectors. They consume semantics only.
- Modules own one importing feature's local selectors. They consume semantics and
  may inherit intentionally named global component classes; they do not redefine
  global owners or consume primitives.
- `frontend/src/index.css` owns global imports and declares the four layers once.
  Modules are imported by their owning frontend module and enter `modules`.
- Add semantic or component-owner gaps as proposed decisions; do not bypass the
  dependency direction with a primitive reference or duplicate selector.

Mechanically checkable rules are to be added test-first: layer declarations and
import ownership, file-to-layer mapping, forbidden direct primitive consumers,
semantic-to-primitive-only references, and orphan/duplicate module ownership.

## Consequences

The hierarchy is explicit and reviewable, while existing physical paths remain
stable. Some base files are conceptually component-layer owners, and a module may
need both a global shared class and a local module class. The trade-off avoids a
repository-wide file migration.

## Examples

Current positive precedent: `frontend/src/styles/base/primitive.css` defines raw
values consumed by `frontend/src/styles/base/semantic.css`. Current gaps include
direct primitive references in `styles/components/*.css` and `styles/modules/*.css`,
obsolete layer names in `frontend/src/index.css`, and stale paths in
`frontend/src/styles/style-audit.test.ts`. See proposed ADR-0063.
