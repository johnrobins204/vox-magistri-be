---
description: "Frontend React and TypeScript conventions for frontend/**."
applyTo: "frontend/**"
---
Repository-wide workflow policy is owned by
[.github/copilot-instructions.md](../../.github/copilot-instructions.md); use
the React and TypeScript conventions below only when editing this scope.

- Reuse nearby React components, hooks, types, API helpers and test patterns
  before introducing a new abstraction.
- Keep client payloads and read models aligned with existing typed backend
  contracts; do not silently create a parallel client domain model.
- Preserve stable component identity, accessible semantics, keyboard behavior
  and existing state-lifecycle behavior unless the task changes it explicitly.
- Add focused Vitest coverage under `frontend/src` for behavior or
  configuration changes, and run `npm run test` plus `npm run build` in
  `frontend/`.
- Keep dependencies unchanged unless the assigned work package explicitly
  requires one; do not add tooling prescriptions beyond the installed package
  scripts.

## CSS ownership and package checks

- CSS architecture is
  `primitives -> semantics -> components -> modules`, with leftward-only
  dependencies. Primitives define raw values, semantics define purpose roles,
  components define shared/global UI, and modules define feature-local styles.
- `frontend/src/index.css` is the one global import owner. It imports each
  global stylesheet once. A component that owns a `.module.css` file imports it
  directly; that module stylesheet is never imported globally or by another
  component.
- The CSS Developer owns CSS and styling. The React Developer owns React/TSX
  structure and structural TypeScript/Vitest tests. Python governance/lint
  checks belong to the Python Developer, while agent/workflow documentation and
  tooling docs belong to a separate documentation/tooling package.
- Keep implementation packages test-first. Proposed semantic, ADR or pattern
  changes block implementation until explicit human acceptance; changing an
  accepted pattern requires architect review plus human sign-off.
