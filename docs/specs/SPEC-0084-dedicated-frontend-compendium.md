---
id: SPEC-0084
requirement: REQ-0095
adr: ADR-0065
status: implemented
date: 2026-12-17
---

# Dedicated frontend compendium

## 1. Requirement

[REQ-0095](../requirements/LOG.md#req-0095); accepted
[ADR-0065](../adr/0065-dedicated-frontend-compendium-composition.md).

- **Acceptance record (2026-12-17):** the human explicitly accepted ADR-0065
  and PAT-ARCH-032 together as the sole frontend-only approval gate. This
  satisfies the only acceptance gate; do not request or create another, and it
  does not mark implementation complete.
- `compendium-browser` owns one domain registry and dedicated composition for
  species, classes, weapons, rules, creatures and backgrounds; neighboring
  features consume only its public barrel.
- Search is client-side for the selected full catalog. Reuse the five existing
  GET clients and add only the frontend model/client missing for backgrounds.
- Campaign Explorer retains one contextual compendium workspace; domain
  selection, loading, filtering and retry state stay inside the feature.
- Ordering is WP-1 governance tests, WP-2 React behavior/structure, WP-3 CSS,
  then WP-4 evidence/handoff record. No package may edit `app/`. The gate is now
  satisfied, and the dependency-ordered ownership handoff ran WP-1 → WP-2 →
  WP-3 → WP-4 without transferring backend or product work into the
  documentation package.

## 2. Test Spec

Every package is test-first. After the one combined human acceptance, edit or
create only that package's listed tests, run them to observe the stated red
failure, then edit its listed implementation or documentation files. The
focused frontend gates are `npm run test` and `npm run build` from `frontend/`;
the Python gate is the named focused pytest invocation, followed by
`scripts/gate.sh` after WP-4.

### WP-1

| ID | What is exercised | Expected observable outcome | Target file |
|---|---|---|---|
| REQ95-GATE-01 | Coupled authority status and links | ADR-0065, PAT-ARCH-032 and their INDEX entry are all accepted together after approval, remain mutually linked, and no partially accepted pair passes | `tests/test_patterns.py` |
| REQ95-GOV-01 | Specification package ownership and scope | This spec names exactly four one-writer packages: Python governance, documentation-only workflow, React structural/behavior, and CSS; each package is test-first and frontend-only | `tests/test_patterns.py` |
| REQ95-GOV-02 | Backend-gap separation | The spec records catalog discovery/server search and the missing backgrounds frontend model/client as separate gaps; it contains no backend file, route, model, service or test work package | `tests/test_patterns.py` |

### WP-2

| ID | What is exercised | Expected observable outcome | Target file |
|---|---|---|---|
| COMP-REG-01 | Six-domain registry and lazy selection | The registry contains species, classes, weapons, rules, creatures and backgrounds; selecting a domain calls only that domain's frontend client and renders its label | `frontend/src/features/compendium-browser/Compendium.test.tsx` |
| COMP-UI-01 | Browse, search and entry presentation | Name/id lookup is case-insensitive; matching entries expose truthful domain fields, and no-match/empty results are distinct announced states | `frontend/src/features/compendium-browser/Compendium.test.tsx` |
| COMP-STATE-01 | Load, failure, retry and stale work | Initial and domain-change loads expose status; a failed load supports retry; an older request cannot replace a newer selected catalog | `frontend/src/features/compendium-browser/Compendium.test.tsx` |
| COMP-EXPLORER-01 | Retained contextual host | Campaign Explorer offers one Compendium workspace, preserves it while its domain controls change, and closes it when another entity/note workspace is selected | `frontend/src/features/campaign-browser/CompendiumIntegration.test.tsx` |
| COMP-STRUCT-01 | Public barrel boundary | Campaign Explorer imports the dedicated composition through `features/compendium-browser/index.ts`; no neighboring feature imports compendium internals, and the barrel exports the composition plus only intended public types/hooks | `frontend/src/features/compendium-browser/compendium.structure.test.ts` |
| COMP-API-01 | Backgrounds read adaptation | `getBackgrounds` GETs `/api/v1/reference/backgrounds`, returns its `backgrounds` envelope and preserves backend fields through the typed frontend model | `frontend/src/shared/lib/api.test.ts` |

### WP-3

| ID | What is exercised | Expected observable outcome | Target file |
|---|---|---|---|
| COMP-CSS-01 | Dedicated feature-module ownership | `Compendium.module.css` is the only stylesheet for the compendium composition, is wrapped in `@layer modules`, and is imported only by the owning `Compendium.tsx` | `frontend/src/styles/compendium.css.test.ts` |
| COMP-CSS-02 | Leftward dependency direction | Compendium CSS uses semantic/component values as applicable, never primitive variables, another stylesheet import, or a module owned elsewhere | `frontend/src/styles/compendium.css.test.ts` |
| COMP-CSS-03 | Responsive and accessible states | Domain controls, search, results and state messages reflow without horizontal overflow; focus, selected, loading and empty/error states remain visible and reachable | `frontend/src/styles/compendium.css.test.ts` |
| COMP-CSS-04 | One global import owner | `frontend/src/index.css` imports no compendium module and the existing global layer/import inventory continues to pass | `frontend/src/styles/style-audit.test.ts` |

### WP-4

| ID | What is exercised | Expected observable outcome | Target file |
|---|---|---|---|
| REQ95-DOC-01 | Combined acceptance record | The exact single human decision is recorded for ADR-0065 and PAT-ARCH-032, both are accepted, and no additional human gate is requested | `tests/test_patterns.py` |
| REQ95-DOC-02 | Handoff and evidence trail | The spec records each package's red/green evidence, ownership, verification commands, and the retained frontend/backend boundary without changing application behavior | `tests/test_patterns.py` |

## 3. Work Packages

### WP-1: Add coupled frontend-compendium governance checks

- **Code-writer:** Python Developer
- **Files:** `tests/test_patterns.py`; no application, frontend, ADR, pattern or
  specification file.
- **Inputs:** The 2026-12-17 human decision accepted ADR-0065, PAT-ARCH-032 and
  their INDEX status together as the sole gate. This SPEC-0084 draft defines
  four packages and the two backend gaps; no implementation is complete.
- **Outputs:** Focused source tests for coupled acceptance status, four package
  ownership, test-first scope, package order, backend-gap separation and final
  evidence recording.
- **Acceptance criteria:** **Recorded gate:** use the explicit 2026-12-17
  human decision accepting ADR-0065 and PAT-ARCH-032 together; do not request or
  infer another gate. Then add REQ95-GATE-01, REQ95-GOV-01 and
  REQ95-GOV-02 and run them before product work. Expected red evidence is
  limited to the final-evidence updates still awaiting WP-4; the coupled
  acceptance/status checks are green from the recorded gate. Backend
  implementation and product assertions MUST NOT be used to make the tests
  pass. Keep scans path-bounded, exclude historical content, and do not mutate
  backlog/LOG. Retain the red result as WP-1 evidence and pass all WP-1 tests
  after WP-4.
- **Patterns used/created:** PAT-ARCH-024 (accepted), PAT-ARCH-032 (accepted by
  the recorded sole gate), PAT-SPEC-001 (proposed); none created.

### WP-2: Build the barrel-composed React compendium and integration

- **Code-writer:** React Developer
- **Files:** `frontend/src/types.ts`; `frontend/src/shared/lib/api.ts`;
  `frontend/src/shared/lib/api.test.ts`;
  `frontend/src/features/compendium-browser/types.ts`;
  `frontend/src/features/compendium-browser/domainRegistry.ts` (new);
  `frontend/src/features/compendium-browser/Compendium.tsx` (new);
  `frontend/src/features/compendium-browser/useCompendiumBrowser.ts`;
  `frontend/src/features/compendium-browser/compendiumBrowserLogic.ts`;
  `frontend/src/features/compendium-browser/components/ReferenceEntryCard.tsx`;
  `frontend/src/features/compendium-browser/index.ts`;
  `frontend/src/features/compendium-browser/Compendium.test.tsx` (new);
  `frontend/src/features/compendium-browser/compendium.structure.test.ts` (new);
  `frontend/src/features/campaign-browser/types.ts`;
  `frontend/src/features/campaign-browser/campaignBrowserLogic.ts`;
  `frontend/src/features/campaign-browser/useCampaignExplorer.ts`;
  `frontend/src/features/campaign-browser/components/CampaignExplorerSections.tsx`;
  `frontend/src/features/campaign-browser/CampaignExplorer.tsx`;
  `frontend/src/features/campaign-browser/CompendiumIntegration.test.tsx` (new).
  No CSS, Python, backend or documentation file.
- **Inputs:** The exact one human decision accepted ADR-0065 and PAT-ARCH-032
  together; WP-1 has retained the expected governance red evidence. The
  authority files and INDEX are accepted. Existing
  GET clients/models cover species, classes, weapons, rules and creatures;
  `/api/v1/reference/backgrounds` returns the existing `Background` shape;
  Campaign Explorer currently owns two reference leaves. React 18 and current
  Vitest/testing-library dependencies remain unchanged.
- **Outputs:** A typed six-domain registry, lazy loader/filter path, dedicated
  accessible composition, backgrounds frontend model/client, Campaign Explorer
  integration, and test-first barrel/behavior coverage.
- **Acceptance criteria:** **Recorded gate:** the same 2026-12-17 human
  acceptance of ADR-0065 and PAT-ARCH-032 is sufficient; do not request another
  acceptance for this package.
  First add COMP-REG-01 through COMP-API-01 and run the focused tests to observe
  missing composition/registry/backgrounds/barrel failures; no production edit
  is allowed during the red step. Implement one selected-domain-at-a-time
  controller with loading, error/retry, empty and filtered states. Search at
  least `name` and `id`, without importing the campaign-asset search services
  identified as unsuitable; reuse existing clients for five domains and add
  only the backgrounds frontend wire model/client. External Campaign Explorer
  composition MUST use the feature barrel, private helpers remain inside the
  feature, and the Explorer retains one compendium identity while domain
  selection changes. Render truthful common and domain-specific fields for all
  six catalogs without inventing prose. Preserve Character species selection.
  Run focused Vitest, `npm run test`, and `npm run build`; do not edit CSS,
  backend files, dependencies or authority status. Pass COMP-REG-01 through
  COMP-STRUCT-01 and COMP-API-01.
- **Patterns used/created:** PAT-ARCH-017 (accepted), PAT-ARCH-032
  (human-accepted; authority status recorded before WP-1); none created.

### WP-3: Add the module-owned compendium visual treatment

- **Code-writer:** CSS Developer
- **Files:** `frontend/src/styles/modules/Compendium.module.css` (new);
  `frontend/src/features/compendium-browser/Compendium.tsx` (module import and
  class hooks only); `frontend/src/styles/compendium.css.test.ts` (new);
  `frontend/src/styles/style-audit.test.ts`. No other TSX behavior, global
  component stylesheet, backend, Python or documentation file.
- **Inputs:** WP-2 has a stable, tested `Compendium.tsx` and semantic controls.
  The exact human decision accepted ADR-0065/PAT-ARCH-032 and their INDEX status.
  Existing four-layer CSS architecture, semantic
  variables, component styles, Vitest source audit and `frontend/src/index.css`
  are the visual baseline.
- **Outputs:** One compendium-owned CSS module, tests for module ownership and
  responsive states, and only the owner component's required module class
  wiring.
- **Acceptance criteria:** **Prerequisites:** the single ADR-0065/PAT-ARCH-032
  gate is satisfied, WP-2 behavior tests are complete, and WP-2 class hooks are
  stable. Add
  COMP-CSS-01 through COMP-CSS-04 and run them first; expected red evidence is
  the missing module/owner import, not a React behavior failure. Implement
  visual treatment with dependencies
  `primitives -> semantics -> components -> modules`: the module may consume
  semantic/component roles but MUST NOT reference `--primitive-*`, import a
  stylesheet, or be imported globally. `Compendium.tsx` is the sole importer;
  `frontend/src/index.css` remains the one global import owner and gains no
  module import. Reflow controls/results/state text at narrow widths, preserve
  readable focus/selected/loading/error states, and change no product behavior,
  catalog calls, text, accessibility tree or dependency. Run focused Vitest,
  `frontend/src/styles/style-audit.test.ts`, `npm run test`, and `npm run
  build`. Pass COMP-CSS-01 through COMP-CSS-04.
- **Patterns used/created:** PAT-ARCH-031 (proposed) and PAT-ARCH-032
  (accepted); none created.

### WP-4: Record the combined decision, evidence and frontend-only handoff

- **Code-writer:** Python Developer (workflow/docs route)
- **Files:** `docs/adr/0065-dedicated-frontend-compendium-composition.md`;
  `docs/patterns/architecture/PAT-ARCH-032-dedicated-frontend-feature-barrel-composition.md`;
  `docs/patterns/INDEX.md`; `docs/specs/SPEC-0084-dedicated-frontend-compendium.md`.
  No application, frontend source, visual source, generated backlog or LOG
  file.
- **Inputs:** Exactly one human decision already accepted ADR-0065 and
  PAT-ARCH-032 together; the acceptance update recorded the accepted authority
  statuses before WP-1. WP-1 supplied governance checks, and WP-2/WP-3 have
  completed red/green frontend and CSS evidence. No backend gap has been
  implemented.
- **Outputs:** A documentation-only record verifying the accepted/linked
  authority statuses, final evidence, ownership, red/green results, dependency
  order, verification commands, handoff and frontend/backend scope. A separately
  stated final implementation status remains pending until WP-4.
- **Acceptance criteria:** **Recorded gate:** use only the original combined
  human decision; do not request or invent another approval. Run
  REQ95-DOC-01/02 first and observe only the missing final-evidence failures,
  then update only the listed documentation. Verify both authority artifacts and
  INDEX remain accepted together and retain REQ-0095/SPEC-0084 links. Record the
  actual WP-1 through WP-3 red/green
  evidence and the WP-4 verification, not planned evidence. Separately identify,
  without planning: no catalog-discovery endpoint, no server-side catalog
  search, and the now-completed frontend-only backgrounds model/client. Do not
  edit backend or product files, create CSS, or claim unrun commands. Pass
  REQ95-GATE-01 through REQ95-DOC-02, run the focused pytest checks, then
  `scripts/gate.sh`.
- **Patterns used/created:** PAT-ARCH-024 (accepted), PAT-ARCH-032 (accepted
  by the recorded gate); none created.

## Verification evidence

- **WP-1 — Python Developer / governance:** the focused pattern run produced
  **1 expected failure and 2 passed while final WP-4 evidence was pending**.
  The red was limited to the missing final-evidence section; coupled
  acceptance and ownership checks already passed. Ruff and Black passed.
  Package commands were the named focused `scripts/gate.sh` pytest check plus
  Ruff and Black. This package added no product behavior.
- **WP-2 — React Developer / behavior and structure:** the initial focused
  Vitest red run failed only for the expected missing
  composition/registry/backgrounds/barrel. Green evidence was **41 focused
  tests passed**, **204 full frontend tests passed**, and `npm run build`
  passed. Package commands were focused Vitest, `npm run test`, and
  `npm run build` from `frontend/`. WP-2 completed the frontend-only
  backgrounds model/client.
- **WP-3 — CSS Developer / visual treatment:** the initial focused CSS red run
  had **4 expected CSS failures**. Green evidence was **3 compendium CSS tests
  passed**, **5 style-audit tests passed**, **208 full frontend tests passed**,
  and `npm run build` passed. Package commands were focused compendium CSS
  tests, `frontend/src/styles/style-audit.test.ts`, `npm run test`, and
  `npm run build` from `frontend/`.
- **WP-4 — Python Developer (workflow/docs route):** the focused
  `test_req95_gate_01_coupled_acceptance_links_and_final_evidence` run was red
  with only the expected missing final-evidence failure. Green focused
  REQ95-GATE/GOV/DOC verification then passed **5 tests**. The package command
  was `scripts/gate.sh tests/test_patterns.py -k 'req95_gate or req95_gov or
  req95_doc'`; `scripts/quick-regression.sh` also passed **23 tests**.
  The latest `scripts/gate.sh` rerun stopped in pytest with **9 failed, 2251
  passed, 4 skipped** in unrelated worktree areas, before Ruff, Black, frontend
  install/test/build. A separate full `npm run test` rerun passed **209 tests**,
  and a separate `npm run build` rerun passed. Ownership is final
  documentation, evidence and handoff only; no application, frontend, visual,
  backend, backlog, LOG or test file is changed by this package.

The completed implementation preserves the frontend/backend boundary: all
compendium behavior, registry composition, typed backgrounds adaptation and
CSS are frontend-owned. **Backend gaps (not planned):** no catalog-discovery endpoint and no server-side catalog search. The pre-existing
`/api/v1/reference/backgrounds` endpoint needed no backend change; its missing
frontend model/client is now completed frontend-only.

The dependency order and handoff were
WP-1 governance → WP-2 barrel-composed behavior/structure → WP-3 module-owned
CSS → WP-4 accepted-decision/evidence record. The handoff is complete after
WP-4 verification; no backend implementation package is implied by this
frontend feature.

## 4. Other Details (at most ten lines)
- **Risks:** six differently shaped catalogs can drift in presentation, or a stale request can overwrite the selected domain; registry exhaustiveness and stale-work tests bound both.
- **Risks:** a global or duplicate module import would break ownership; the CSS source audit and build gate are mandatory.
- **Rollback plan:** revert WP-4 docs, WP-3 CSS, WP-2 React and WP-1 governance tests in reverse order; the change has no database, endpoint or persisted-data migration.
- **Backend gaps (not planned):** no catalog-discovery endpoint and no server-side catalog search; full-list GETs already support this feature.
- **Backend gap (not planned):** `/api/v1/reference/backgrounds` exists, but its frontend model/client is absent from the original baseline; WP-2 completed that frontend-only adaptation.
- **Patterns applied/created:** PAT-ARCH-017/024 accepted; PAT-ARCH-031 proposed; PAT-ARCH-032 accepted at the recorded 2026-12-17 human gate before WP-1; none created.
- **Non-goals:** backend routes/services/models/tests, catalog discovery or server search, new reference data, standalone modal, dependencies, compatibility aliases, mobile hardening, or product behavior in workflow/docs.
