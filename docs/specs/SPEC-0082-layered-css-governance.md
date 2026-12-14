---
id: SPEC-0082
requirement: REQ-0092
adr: ADR-0063
status: draft
date: 2026-12-14
---

# Four-layer CSS governance and regression protection

## 1. Requirement

[REQ-0092](../requirements/LOG.md#req-0092); proposed [ADR-0063](../adr/0063-css-layer-dependency-architecture.md).

- Use one logical order: `primitives -> semantics -> components -> modules`, with leftward-only dependencies.
- Keep `frontend/src/index.css` as the sole global import owner; CSS modules remain owned by their importing feature and enter `modules`.
- Add or reshape semantic roles only through proposed review; proposed ADR-0063 and PAT-ARCH-031 do not authorize CSS or policy implementation.
- Split frontend architecture lint, CSS migration, Python governance lint and workflow/documentation changes into isolated packages.
- No implementation package starts until the human explicitly accepts the governing proposed ADR and pattern.

## 2. Test Spec

Write and run each package's tests before its fixes. A red result is valid before the named fix only when it reports the stated obsolete layer, dependency, ownership or workflow condition. Final gates are focused Vitest, the focused pytest pattern linter, `npm run build`, and the repository gate as applicable.

### WP-1

| ID | Exercise | Expected outcome | Target file |
|---|---|---|---|
| CSS-LAY-01 | Inspect `index.css` | Exactly four ordered layers are declared (`primitives`, `semantics`, `components`, `modules`); every current global stylesheet is imported exactly once into its declared owner; no module stylesheet is globally imported | `frontend/src/styles/style-audit.test.ts` |
| CSS-DEP-01 | Inventory primitive and semantic custom properties | `primitive.css` consumes no other layer; `semantic.css` references primitive properties only; every component/module/custom-property consumer outside those files has no `--primitive-` reference | `frontend/src/styles/style-audit.test.ts` |
| CSS-OWN-01 | Map component and module styles to owners | `base/{base,layout,controls,modals}.css` and `components/*.css` are `components`; each `modules/*.module.css` wraps itself in `@layer modules`, has exactly one TypeScript/TSX owner, and is not imported by `index.css` | `frontend/src/styles/style-audit.test.ts` |
| CSS-OWN-02 | Check receipt diagnostic ownership | `AdminCard.tsx` is the sole owner/importer of `ReceiptDiagnostic.module.css`, and receipt classes are no longer globally duplicated | `frontend/src/styles/style-audit.test.ts` |
| CSS-RED-01 | Run WP-1 tests before WP-2 | The new tests fail only on the present seven-layer declaration, direct primitive references, and orphaned modules; after WP-2 they all pass | `frontend/src/styles/style-audit.test.ts` |

### WP-2

| ID | Exercise | Expected outcome | Target file |
|---|---|---|---|
| CSS-BUILD-01 | Import all styles through the four-layer contract and compile | Vite/TypeScript builds with no CSS-module type, import, duplicate-import, unknown-class or missing-file failure | `frontend/src/index.css` plus named owner TSX files |
| CSS-BEH-01 | Run existing behavior coverage for affected owners | Existing receipt, about, character creator/wizard, consequence and campaign dialog behaviors remain observable and passing; only class/style hooks may change | `frontend/src/components/AdminCard.test.tsx`, `AboutModel.test.tsx`, `character/CharacterCreator.test.tsx`, `character/wizard/CharacterWizard.coverage.test.tsx`, `CharacterWizard.test.tsx`, `ConsequenceSelector.test.tsx`, `ConsequenceTile.test.tsx`, `NewCampaignModal.test.tsx` |
| CSS-REG-01 | Rerun the WP-1 architecture suite after migration | All layer declaration, dependency, ownership, module import and receipt checks pass without exclusions | `frontend/src/styles/style-audit.test.ts` |

### WP-3

| ID | Exercise | Expected outcome | Target file |
|---|---|---|---|
| GOV-01 | Inspect four-layer policy text in named agent/instruction/skill documents | Every implementation or handoff entry that owns CSS, orchestration or cleanup names the four layers and requires human acceptance of proposed ADRs/patterns first | `tests/test_patterns.py` |
| GOV-02 | Inspect CSS skill path and dependency guidance | Obsolete `tokens.css`, `primitives.css`, `motion.css`, `responsive.css` and seven-layer guidance is absent from the CSS skill; documented dependencies point left only | `tests/test_patterns.py` |
| GOV-03 | Inspect proposed governance artifacts and index | ADR-0063 and PAT-ARCH-031 retain `status: proposed` and consistent links/status until an explicit human acceptance action; no test marks either accepted | `tests/test_patterns.py` |
| GOV-04 | Inspect package-role boundaries | Coworking/spec guidance keeps CSS, lint/tooling and workflow/docs work in separately named routes and never assigns product implementation to workflow documentation work | `tests/test_patterns.py` |
| GOV-RED-01 | Run focused governance tests before WP-4 | Failures identify only stale skill/workflow wording; after WP-4 the focused test passes | `tests/test_patterns.py` |

### WP-4

| ID | Exercise | Expected outcome | Target file |
|---|---|---|---|
| DOC-01 | Rerun WP-3 governance checks after documentation edits | GOV-01 through GOV-04 pass; no proposed status is changed and no obsolete CSS path remains in the named surfaces | `tests/test_patterns.py` |
| DOC-02 | Verify the documented developer flow | Frontend, workflow reference, design and skills text identifies one CSS owner, one acceptance gate, test-first package execution and the three separate package categories | `.github/skills/new-req/SKILL.md`, `.github/skills/wrap-up/SKILL.md`, `frontend/README.md`, `docs/agentic-workflow-reference-architecture.md` |

## 3. Work Packages

### WP-1: Add failing four-layer frontend architecture checks
- **Code-writer:** React Developer
- **Files:** `frontend/src/styles/style-audit.test.ts`; no production or documentation files.
- **Inputs:** The proposed logical model is in ADR-0063/PAT-ARCH-031; current `index.css` declares seven names, component/module files directly reference primitive properties, modules are orphaned, and `ReceiptDiagnostic.module.css` has no TypeScript owner.
- **Outputs:** One focused Vitest suite that inventories the exact four layers, global import mapping, leftward dependencies, module wrappers/import ownership, and receipt ownership; replace obsolete-path assertions with current paths.
- **Acceptance criteria:** Add tests before WP-2 and confirm they fail for CSS-LAY-01, CSS-DEP-01 or CSS-OWN-01/02 on the named current drift, not on missing fixtures. Do not edit CSS or TSX. Once WP-2 is complete, run this file and `npm run build`; no allowlist, snapshot or temporary exclusion is permitted for a direct primitive reference or orphaned module. This package may define the regression contract while ADR-0063/PAT-ARCH-031 remain proposed, but it MUST NOT be treated as implementation approval.
- **Patterns used/created:** PAT-ARCH-031 (proposed); PAT-SPEC-001 (proposed); no new pattern.

### WP-2: Converge styles and module consumers on four layers
- **Code-writer:** CSS Developer
- **Files:** `frontend/src/index.css`; `frontend/src/styles/base/{primitive,semantic,base,layout,controls,modals}.css`; `frontend/src/styles/components/{AdminCard,CampaignExplorer,CampaignNoteEditor,CharacterRail,Combat,Menu,NarrativeLog,NarrativeLogBubble,NarrativeLogComposer,NarrativeLogCorrections,NarrativeLogEntityCard,NarrativeLogEntityMark,ReferenceBrowser,RollCards,Roster,SceneBar,SlashPicker}.css`; `frontend/src/styles/modules/{AboutModal,CharacterCreatorModal,CharacterWizardModal,ConsequenceTiles,DiaryModal,NewCampaignModal,ReceiptDiagnostic,SpeciesBrowserModal,WorldBuilderModal}.module.css`; `frontend/src/components/AboutModel.tsx`, `AdminCard.tsx`, `DiaryModal.tsx`, `NewCampaignModal.tsx`, `SpeciesBrowser.tsx`, `WorldBuilderModal.tsx`, `character/CharacterCreator.tsx`, `character/wizard/CharacterWizard.tsx`, `character/wizard/ConsequenceSelector.tsx`, `character/wizard/ConsequenceTile.tsx`; `frontend/src/components/AdminCard.test.tsx`, `AboutModel.test.tsx`, `NewCampaignModal.test.tsx`, `character/CharacterCreator.test.tsx`, `character/wizard/CharacterWizard.coverage.test.tsx`, `CharacterWizard.test.tsx`, `ConsequenceSelector.test.tsx`, `ConsequenceTile.test.tsx` only when a class hook changes.
- **Inputs:** Explicit human acceptance of ADR-0063 and PAT-ARCH-031; WP-1 red tests characterize the complete migration; current files and component behavior are the visual baseline; semantic additions remain proposed until that acceptance.
- **Outputs:** A four-layer `index.css`; component-layer global styles that consume semantics rather than primitives; semantic-only additions justified by repeated current needs; module CSS wrapped in `modules` and imported exactly once by each named feature owner; minimal TSX class-hook updates, including receipt diagnostics owned by `AdminCard.tsx`.
- **Acceptance criteria:** Do not begin this package while either governing artifact is unaccepted. Preserve selectors, responsive behavior, accessibility, motion, text and visible output outside class-name hashing. `primitive.css` consumes no layer; `semantic.css` consumes only primitives; base/control/layout/modal and global component styles consume semantics only; modules consume semantics and optionally explicitly named global component classes, never primitives or other stylesheets. Keep `ReceiptDiagnostic.module.css` solely with `AdminCard`; do not invent a receipt feature. Satisfy the WP-1 and WP-2 test specs, focused affected Vitest suites, and `npm run build`. Add no dependency, CSS framework, global module import or compatibility alias.
- **Patterns used/created:** PAT-ARCH-031 (proposed); no new pattern.

### WP-3: Enforce workflow and acceptance governance with Python tests
- **Code-writer:** Python Developer
- **Files:** `tests/test_patterns.py`; no `.github/`, ADR, pattern, CSS or frontend production files.
- **Inputs:** WP-4's named documentation surfaces exist; PAT-ARCH-024 governs canonical human-gated agent configuration; ADR-0063 and PAT-ARCH-031 are currently proposed.
- **Outputs:** Focused source/text assertions for four-layer CSS guidance, obsolete-path removal, leftward dependency wording, human-acceptance handoffs, package-role separation, and consistency of proposed artifact status/linkage.
- **Acceptance criteria:** Write GOV-01 through GOV-04 first and demonstrate GOV-RED-01 against the stale current wording. Keep checks small, named and path-bounded; do not parse or mutate generated requirements/backlog aggregates, and do not import frontend code. The tests MUST reject an agent statement that permits CSS implementation from an unaccepted proposal or that assigns CSS/product implementation to workflow/package documentation. They MUST NOT mark, infer or auto-accept ADR-0063/PAT-ARCH-031; human acceptance remains an out-of-band explicit action. After WP-4, run this focused pytest suite and the repository gate.
- **Patterns used/created:** PAT-ARCH-024 (accepted); PAT-ARCH-031 and PAT-SPEC-001 (proposed); no new pattern.

### WP-4: Align CSS skill, coworking workflow and documentation
- **Code-writer:** Python Developer
- **Files:** `.github/agents/{css-developer,coworking,spec-writer,session-cleanup}.agent.md`; `.github/instructions/frontend.instructions.md`; `.github/copilot-instructions.md`; `.github/skills/{new-req,wrap-up}/SKILL.md`; `docs/agentic-workflow-reference-architecture.md`; `docs/design/playboard-brief.md`; `frontend/README.md`; no CSS, TSX or pattern/ADR status file.
- **Inputs:** The WP-3 checks name each required invariant; ADR-0063/PAT-ARCH-031 remain proposed until explicit human acceptance; existing CSS source and visual design are the baseline.
- **Outputs:** CSS-skill ownership and current paths; orchestrator/spec/cleanup acceptance gates; one-writer package boundaries for CSS, lint/tooling and docs; frontend and workflow documentation describing the four layers, module ownership and leftward dependencies; skills that require acceptance before implementation.
- **Acceptance criteria:** Remove stale seven-layer/path guidance and document the exact `primitives -> semantics -> components -> modules` ownership. Say that proposed semantic or pattern changes remain proposed and block implementation until explicit human acceptance; changing an accepted pattern still requires architect review plus human sign-off. Keep CSS work with CSS Developer, frontend structural lint with React Developer, Python governance lint with Python Developer, and docs with the documentation/tooling package. Do not implement product CSS, mark ADR/pattern accepted, mutate backlog/log, or alter visual design decisions. Satisfy DOC-01/02 and the full focused `tests/test_patterns.py` gate.
- **Patterns used/created:** PAT-ARCH-024 (accepted); PAT-ARCH-031 (proposed); no new pattern.

## 4. Other Details (at most ten lines)
- **Risks:** broad token promotion can change visuals and generated class names can hide stale selectors; the focused audit, existing component tests and build gate bound both.
- **Risks:** wording-only governance can drift; `tests/test_patterns.py` owns executable checks for the named workflow surfaces.
- **Rollback plan:** revert WP-4 docs, WP-3 checks, WP-2 style/consumer edits, then WP-1 audit tests in reverse order; retain any human acceptance decision as separate history.
- **Patterns applied/created:** PAT-ARCH-024 accepted; PAT-ARCH-031 and PAT-SPEC-001 proposed; no new pattern created.
- **Non-goals:** physical CSS directory migration, product redesign, dependency/framework changes, backend behavior, backlog mutation, generated LOG edits, or implicit acceptance of proposed semantics/patterns.
