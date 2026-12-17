---
id: SPEC-0085
requirement: REQ-0096
adr: ADR-0066
status: accepted
date: 2026-12-17
---

# Expose the compendium through the application menu modal

## 1. Requirement

[REQ-0096](../requirements/LOG.md#req-0096); accepted
[ADR-0066](../adr/0066-compendium-application-menu-modal.md), which supersedes
only the host-placement decision in
[ADR-0065](../adr/0065-dedicated-frontend-compendium-composition.md).

- The 2026-12-17 human acceptance of ADR-0066 and the corrected PAT-ARCH-032 is
  the satisfied implementation gate; no additional approval is required.
- Remove every Compendium entry, state path, import and rendered workspace from
  Campaign Explorer while preserving entity, note and combat workspaces.
- Add one application-menu action whose established shell dispatch opens one
  Compendium modal owned by `features/compendium-browser`.
- Preserve the existing six-domain registry, loading/filter/search/retry
  behavior, public barrel boundary and CSS without editing their implementation
  or stylesheet.
- Implement only React/TypeScript behavior, structure and tests. Dependencies,
  CSS, backend/Python product work and backlog/LOG remain unchanged.

## 2. Test Spec

Execute this package test-first. Add or revise the focused tests before product
edits and run them to retain the expected missing-action/modal/wiring and stale
Explorer failures. Then implement, run focused Vitest, full `npm run test`, and
`npm run build` from `frontend/`.

### WP-1

| ID | What is exercised | Expected observable outcome | Target file |
|---|---|---|---|
| REQ96-MENU-01 | Menu visibility and dispatch | The open application menu presents one accessible `Compendium` item and selecting it dispatches the `compendium` `MenuAction` while closing the menu | `frontend/src/shared/shell/Menu.test.tsx` (new) |
| REQ96-SHELL-01 | Workspace-shell menu lifecycle | Dispatching `compendium` sets only the Compendium open state; closing clears it; unrelated modal actions retain their behavior | `frontend/src/shared/shell/useWorkspaceShell.test.ts` |
| REQ96-MODAL-01 | Feature-owned modal behavior | An open `CompendiumModal` renders the existing six-domain browser inside the shared `Modal`; close, backdrop and Escape use the supplied close callback, and closed state renders nothing | `frontend/src/features/compendium-browser/CompendiumModal.test.tsx` (new) |
| REQ96-STRUCT-01 | Public-barrel composition and shell wiring | `App.tsx` imports `CompendiumModal` only from `features/compendium-browser`; the barrel exports it; neighboring consumers do not import its internal implementation; `App.tsx` connects shell open/close state | `frontend/src/features/compendium-browser/compendium.structure.test.ts` |
| REQ96-EXPLORER-01 | Explorer removal without regressions | Campaign Explorer has no Compendium/reference control, import, node, selection state or rendered browser, while entity selection, notes and combat entry remain operational | `frontend/src/features/campaign-browser/CompendiumIntegration.test.tsx` |
| REQ96-PRESERVE-01 | Six-domain behavior and style ownership | Existing focused compendium behavior and CSS-ownership suites remain green with the registry, loaders, filtering, retry/stale-work behavior and module owner unchanged | `frontend/src/features/compendium-browser/Compendium.test.tsx`; `frontend/src/features/compendium-browser/compendium.structure.test.ts`; `frontend/src/styles/compendium.css.test.ts`; `frontend/src/styles/style-audit.test.ts` |

## 3. Work Packages

### WP-1: Move the Compendium host to the application menu modal

- **Code-writer:** React Developer
- **Files:** `frontend/src/shared/shell/Menu.tsx`;
  `frontend/src/shared/shell/Menu.test.tsx` (new);
  `frontend/src/shared/shell/useWorkspaceShell.ts`;
  `frontend/src/shared/shell/useWorkspaceShell.test.ts`;
  `frontend/src/features/compendium-browser/CompendiumModal.tsx` (new);
  `frontend/src/features/compendium-browser/CompendiumModal.test.tsx` (new);
  `frontend/src/features/compendium-browser/index.ts`;
  `frontend/src/features/compendium-browser/compendium.structure.test.ts`;
  `frontend/src/features/campaign-browser/CompendiumIntegration.test.tsx`;
  `frontend/src/features/campaign-browser/CampaignExplorer.tsx`;
  `frontend/src/features/campaign-browser/campaignBrowserLogic.ts`;
  `frontend/src/features/campaign-browser/useCampaignExplorer.ts`;
  `frontend/src/features/campaign-browser/types.ts`;
  `frontend/src/features/campaign-browser/components/CampaignExplorerSections.tsx`;
  `frontend/src/features/campaign-browser/index.ts`;
  `frontend/src/App.tsx`.
  Verification-only, do not edit:
  `frontend/src/features/compendium-browser/Compendium.tsx`;
  `frontend/src/features/compendium-browser/Compendium.test.tsx`;
  `frontend/src/styles/compendium.css.test.ts`;
  `frontend/src/styles/style-audit.test.ts`;
  `frontend/src/styles/modules/Compendium.module.css`.
- **Inputs:** ADR-0066 and PAT-ARCH-032 are accepted and together satisfy the
  gate. The six-domain `Compendium`, registry, public barrel and CSS module are
  implemented and passing. The application already owns `MenuAction`
  dispatch in `useWorkspaceShell` and shared modal behavior in
  `frontend/src/shared/ui/Modal.tsx`; no dependency or backend/API change is
  available or needed.
- **Outputs:** One feature-owned barrel-exported `CompendiumModal`, one menu
  action and shell open/close state, `App.tsx` wiring, complete removal of the
  Explorer host path, focused behavioral/structural tests, and clean staged
  REQ-0096-only changes without a commit.
- **Acceptance criteria:** **Acceptance gate (before implementation):** use the
  recorded 2026-12-17 ADR-0066/PAT-ARCH-032 human acceptance; do not request,
  infer or document another gate. First add/revise `REQ96-MENU-01` through
  `REQ96-EXPLORER-01`, then run them before any product edit and retain the
  expected red evidence for the missing menu/modal/shell/barrel wiring and
  still-present Explorer integration. Implement the menu item and typed action;
  add one shell-owned boolean with open/close functions and dispatch the action
  there, not through `FeatureModal`. Implement `CompendiumModal` inside the
  compendium feature using the shared `Modal`, wrap the existing `Compendium`
  without changing domain behavior, and export only the modal composition
  needed by `App.tsx` through the feature barrel. `App.tsx` MUST import
  `CompendiumModal` through that barrel and mount it with the shell state.
  Remove `REFERENCE_NODES`, reference-node types/exports/rendering, Compendium
  imports, selection state and close/render callbacks from Campaign Explorer;
  do not remove its entity, note or combat paths. Do not edit the Compendium
  component, registry, clients, API models, module stylesheet, global styles or
  dependencies. Pass `REQ96-PRESERVE-01` and all focused tests, then run full
  `npm run test` and `npm run build` from `frontend/`, followed by
  `scripts/quick-regression.sh --frontend`. Verify `git diff --check`, inspect
  status/diff for scope, and stage only this spec plus the listed REQ-0096
  implementation/test files; do not stage unrelated work and do not commit.
  Backlog/LOG, `app/`, `tests/` and documentation other than this spec are
  non-editable for this package. Pass REQ96-MENU-01 through REQ96-PRESERVE-01.
- **Patterns used/created:** PAT-ARCH-032 (accepted); PAT-ARCH-024 (accepted);
  PAT-ARCH-031 (proposed, applied only as a preservation constraint); none
  created.

## 4. Other Details (at most ten lines)
- **Risks:** a duplicated close path, stale shell state or direct feature-internal import could regress modal ownership; focused modal and structural tests bound them.
- **Risks:** removing reference nodes too broadly could disturb Explorer entity/note/combat behavior; the Explorer regression test covers those retained paths.
- **Rollback plan:** unstage and revert WP-1 React/test changes plus this spec; no persisted-data, dependency, API or CSS rollback is needed.
- **Patterns applied/created:** PAT-ARCH-032 and PAT-ARCH-024 accepted; PAT-ARCH-031 proposed and used only to require style preservation; none created.
- **Non-goals:** Compendium domain/search/data changes, CSS or visual-source edits, backend/Python work, dependencies, Campaign Explorer redesign, backlog mutation and commits.
