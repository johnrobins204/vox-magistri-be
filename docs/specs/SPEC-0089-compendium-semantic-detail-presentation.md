---
id: SPEC-0089
requirement: REQ-0100
adr: ADR-0069
status: draft
date: 2026-12-17
---

# Complete semantic Compendium detail presentation

## 1. Requirement

[REQ-0100](../requirements/LOG.md#req-0100); [ADR-0069](../adr/0069-compendium-semantic-detail-presentation.md) is **proposed, not accepted**.

- **Gate G1 — unsatisfied:** human acceptance of ADR-0069's domain-private presenter and typed-residual decisions is required. No WP implementation may begin, no production/test file may be changed, and no acceptance may be inferred from this spec.
- Preserve the six current tabs, lazy loading, filtering/grouping, selection/focus behavior, the modal, and the no-new-route boundary; add none of the six missing Open5e datasets/domains.
- Keep all presenters private to `features/compendium-browser`; do not expand `index.ts`. Preserve PAT-ARCH-032.
- Render reviewed retained fields in field-specific sections; never iterate, stringify, or dump `residual`. Rule residual, duplicate class/background residual, and provenance-only fields are excluded.
- Preserve PAT-ARCH-031. React owns semantic structure/types; CSS changes are limited to readable wrapping, grids, lists, prose/tables and long detail/action layout.

## 2. Test Spec

All package tests are written first and their expected red run is retained before production edits. G1 must be explicitly recorded as human-accepted before any listed command is run. Frontend commands run in `frontend/` and use `npx vitest run <file>`, `npm run test`, and `npm run build`. Existing Compendium tests and style audits remain regression gates.

### WP-1

| ID | What is exercised | Expected observable outcome | Target file |
|---|---|---|---|
| DETAIL-CORE-01 | Species semantics | Description, creature type and character-creation implications appear with labelled sections; traits retain name/order/text, subspecies retain parent context, and no residual object notation appears | `frontend/src/features/compendium-browser/components/ReferenceEntryCard.core.test.tsx` |
| DETAIL-CORE-02 | Class semantics | Description, hit die, primary abilities, saves, non-`NONE` casting, subclass parent and every levelled feature render in level/name order with full rich text | same file |
| DETAIL-CORE-03 | Weapon semantics | Category, damage, optional range/unit, and each retained property render separately with its name, type when present, meaning/description and record-specific detail | same file |
| DETAIL-CORE-04 | Privacy and regression | The three presenters remain unexported and the feature barrel unchanged; existing six-domain tabs, loading, filtering, grouping and selection behavior remain green | same file and `frontend/src/features/compendium-browser/compendium.structure.test.ts` |

### WP-2

| ID | What is exercised | Expected observable outcome | Target file |
|---|---|---|---|
| DETAIL-EXT-01 | Rule semantics | Rich Markdown description renders headings/lists/tables; ordering/provenance residual is not rendered and no JSON/object text appears | `frontend/src/features/compendium-browser/components/ReferenceEntryCard.extended.test.tsx` |
| DETAIL-EXT-02 | Creature promoted fields | A fixture exposes size/type/alignment, AC/armor detail, HP/hit dice, speed, all abilities, saves, skills, defenses, passive perception/senses, languages, CR/XP, traits, actions, bonus actions, reactions and legendary actions with usage/cost | same file |
| DETAIL-EXT-03 | Creature typed residual | Reviewed values show initiative, ability modifiers, attack name/type/to-hit, reach/range/long range/unit, base/extra damage, category and named environments; range/sense facts do not duplicate an untyped dump; unknown keys do not render | same file |
| DETAIL-EXT-04 | Background semantics | Description and every benefit category/content render in stable semantic groups, including unknown future named benefit types; duplicate residual references do not render | same file |
| DETAIL-EXT-05 | Existing frame | Every presenter still renders through the existing card/detail frame with the same heading/focus contract and six-domain navigator lifecycle | same file and `frontend/src/features/compendium-browser/Compendium.test.tsx` |

### WP-3

| ID | What is exercised | Expected observable outcome | Target file |
|---|---|---|---|
| CSS-DETAIL-01 | Ownership/layers | The single module remains under `@layer modules`, has no import/custom property/primitive declaration, and `index.css` plus the one owning TSX import are unchanged | `frontend/src/styles/compendium.detail.css.test.ts` |
| CSS-DETAIL-02 | Semantic hook contract | React's class contract supplies and CSS defines only hooks required by metadata, stat grids, fact lists, rich prose/tables, sections and action blocks; no unused JSON-dump hook exists | same file |
| CSS-DETAIL-03 | Readability | Long rich text, Markdown tables, definition/stat grids and action/benefit content wrap at narrow widths, table overflow remains local, and min-width/scroll ownership prevents page-level horizontal overflow | same file |
| CSS-DETAIL-04 | Interaction states | Existing focus, selection, responsive pane and reduced-motion behavior remain intact; visual additions add no animation or new semantic token | same file and `frontend/src/styles/compendium.css.test.ts` |

## 3. Work Packages

### WP-1: Build private species, class and weapon detail presenters
- **Code-writer:** React Developer
- **Files:** `frontend/src/features/compendium-browser/components/ReferenceEntryCard.tsx`; `frontend/src/features/compendium-browser/components/ReferenceEntryCard.core.test.tsx` (new); `frontend/src/features/compendium-browser/components/SpeciesDetail.tsx` (new); `frontend/src/features/compendium-browser/components/ClassDetail.tsx` (new); `frontend/src/features/compendium-browser/components/WeaponDetail.tsx` (new); `frontend/src/features/compendium-browser/types.ts`; `frontend/src/types.ts`; verify only `index.ts`, `compendium.structure.test.ts`, `Compendium.test.tsx` and `Compendium.tsx`.
- **Inputs:** G1 is human-accepted and explicitly recorded. ADR-0069 remains the authority; current card shell, `CompendiumRichText`, current six domain loaders/types, PAT-ARCH-032 and the existing navigator/detail frame are present.
- **Outputs:** `ReferenceEntryCard` shell delegation to private typed species/class/weapon presenters; narrow residual types for adopted species traits/subspecies and weapon property detail; tests and structural class-hook usage needed by those presenters.
- **Acceptance criteria:** **G1 gates this entire package.** Add DETAIL-CORE-01..04 first, run the focused core test and structural test, and retain the red before changing production. Present complete species/class/weapon data exactly as defined in that test subsection, using headings/sections/definition lists/lists rather than generic normalized rows. Species trait order is source `order` then stable source order; class features sort by first gained level then name; property `desc` and `detail` are distinct labelled prose. Add only shared private primitives with two or more concrete users; do not touch the barrel, route/registry/loaders, navigator behavior, CSS or Python. Pass focused tests, `npm run test`, and `npm run build`.
- **Patterns used/created:** PAT-ARCH-032 (accepted); none created.

### WP-2: Complete rule, creature and background presenters
- **Code-writer:** React Developer
- **Files:** `frontend/src/features/compendium-browser/components/ReferenceEntryCard.tsx`; `frontend/src/features/compendium-browser/components/ReferenceEntryCard.extended.test.tsx` (new); `frontend/src/features/compendium-browser/components/RuleDetail.tsx` (new); `frontend/src/features/compendium-browser/components/CreatureDetail.tsx` (new); `frontend/src/features/compendium-browser/components/BackgroundDetail.tsx` (new); `frontend/src/features/compendium-browser/types.ts`; `frontend/src/types.ts`; `frontend/src/features/compendium-browser/Compendium.test.tsx`; verify only `index.ts` and `CompendiumRichText.tsx`.
- **Inputs:** G1 is human-accepted and WP-1 is merged. Current six-domain card shell and retained backend read models, including creature `residual`, exist; ADR-0069 and the WP-2 Test Spec define the reviewed allowlists.
- **Outputs:** Private rule/creature/background presenters; typed frontend creature residual projection; integration coverage proving the existing frame and all six domains remain operational.
- **Acceptance criteria:** **G1 gates this entire package.** Write DETAIL-EXT-01..05 first, run the focused extended and Compendium tests, and retain red. Rule output uses the existing rich-text renderer and excludes residual. Creature output covers every promoted field listed in DETAIL-EXT-02, signed/display-friendly values, and every semantic action category. Its only adopted residual values are `initiative_bonus`, `modifiers`, `category`, named `environments`, sight/range fields, and `actions[].attacks` fields `name`, `attack_type`, `to_hit_mod`, `reach`, `range`, `long_range`, `distance_unit`, base/extra dice/type/count/bonus and target limitation; all are optional, null-safe and explicitly typed. Background output includes description and every promoted `benefits` entry, with deterministic grouping and no residual cross-reference dump. Do not edit the barrel, route/registry/loaders, navigator mechanics, CSS, backend models/data or Python. Unknown residual keys must be ignored. Pass focused tests, `npm run test`, and `npm run build`.
- **Patterns used/created:** PAT-ARCH-032 (accepted); none created.

### WP-3: Add only the CSS needed for semantic detail readability
- **Code-writer:** CSS Developer
- **Files:** `frontend/src/styles/modules/Compendium.module.css`; `frontend/src/styles/compendium.detail.css.test.ts`; verify only `frontend/src/styles/compendium.css.test.ts`, `frontend/src/styles/style-audit.test.ts`, `frontend/src/index.css` and all React files.
- **Inputs:** G1 is human-accepted and WP-1 and WP-2 are merged with their final `CompendiumModuleClasses` hooks. Existing semantic roles and CSS module ownership are sufficient; no new token or component owner is approved.
- **Outputs:** narrowly scoped module rules for the React-presenter hook contract and source tests for wrapping/layout/readability.
- **Acceptance criteria:** **G1 gates this entire package.** Add CSS-DETAIL-01..04 first, run the detail CSS and existing Compendium CSS tests, and retain red. Then edit only `Compendium.module.css`: consume leftward semantic roles, preserve one `@layer modules` block and the existing owner/import, keep grids and tables within the detail pane, permit local overflow for wide Markdown tables, wrap long prose/actions/facts, and preserve pane/focus/target/reduced-motion behavior. Do not edit TS/TSX, React tests, global styles, semantic tokens, primitives, components-layer CSS or dependencies. No decorative redesign, palette, typography, spacing-system, navigation or modal change. If a required hook is absent or a semantic token is needed, stop and report rather than bridging ownership. Pass focused CSS/style audits, `npm run test`, and `npm run build`.
- **Patterns used/created:** PAT-ARCH-031 and PAT-ARCH-032 (accepted); none created.

## 4. Other Details (at most ten lines)
- **Risks:** long creature stat blocks and Markdown tables can regress pane reflow; deliberately heterogeneous source records can expose missing/ambiguous field shapes.
- **Rollback plan:** revert WP-3, WP-2, then WP-1; the existing `ReferenceEntryCard` renderer, six-tab navigator and CSS module are the rollback baseline.
- **Patterns applied/created:** PAT-ARCH-031 and PAT-ARCH-032, both accepted; no new pattern proposed or created.
- **Non-goals:** the six missing Open5e datasets/domains; backend/ingest/model/data changes; routes, dependencies, navigator redesign, visual redesign, semantic tokens, arbitrary residual JSON, Campaign Explorer work, LOG/backlog mutation or acceptance of ADR-0069.
