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
