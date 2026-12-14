---
id: SPEC-0080
requirement: REQ-0090
adr: null
status: draft
date: 2026-12-14
---

# Guided character-builder UX redesign

## 1. Requirement

[REQ-0090](../requirements/LOG.md#req-0090); no new ADR. This UX refinement is governed by accepted [ADR-0059](../adr/0059-guided-full-character-wizard.md).

- Keep the one deep-cloned canonical `Character` draft, the existing nine-step field ownership, final-step save, complete round trip and all roster callbacks.
- Simplify by progressive disclosure: lead with character-facing choices, group dense fields, and put technical/canonical fallbacks in reachable native disclosures rather than removing them.
- Make progress, validation, catalog availability and recovery explicit; focus and keyboard semantics MUST remain usable on every transition.
- Preserve truthful species/weapon/class catalog behavior and raw editing; do not infer, grant or calculate consequences, add routes/APIs/dependencies, or create a second frontend model.
- Deliver a Figma concept mapped to the existing React and CSS surfaces before production work.

## 2. Test Spec

Write tests first and run `npm run test` and `npm run build` from `frontend/`. Use synthetic complete characters with multiclass, list, map, timestamp and unknown-catalog values; assert public DOM behavior and complete-record equality rather than component internals. Existing semantic hooks may gain accessible labels and disclosure/group hooks, but canonical `data-character-path` values remain the test boundary.

### WP-1

| ID | What is exercised | Expected observable outcome | Target file |
|---|---|---|---|
| UX-PROGRESS-01 | Nine-step progress, helper text, Previous/Next and completion | The current heading, step number, completed/current/upcoming status and concise step guidance are exposed accessibly; Next/Previous retain the draft, and save appears only on Record | `frontend/src/components/character/wizard/CharacterWizard.test.tsx` |
| UX-FOCUS-01 | Initial entry, step transition, validation failure, recovery and Escape | Initial and changed steps focus their headings; an invalid action focuses/announces a recovery alert; recovery reaches the owned field; Escape cancels one wizard level without saving; creator-level Escape still closes the roster | `frontend/src/components/character/wizard/CharacterWizard.test.tsx`, `frontend/src/components/character/CharacterCreator.test.tsx` |
| UX-ERROR-01 | Current-step and final validation | Invalid input blocks only the attempted transition with a human label, canonical path and correction; final-only validation can return to the first invalid step, and no `onSave` call occurs until valid | `frontend/src/components/character/wizard/CharacterWizard.test.tsx` |

### WP-2

| ID | What is exercised | Expected observable outcome | Target file |
|---|---|---|---|
| UX-CORE-01 | Progressive grouping of identity, progression, abilities/proficiencies and combat/resources | Character-facing controls precede `Advanced record details`; native disclosures expose every existing timestamp, slug, ID, list, map and resource field without creating draft state | `frontend/src/components/character/wizard/CharacterWizard.coverage.test.tsx` |
| UX-CORE-02 | Ownership and round-trip preservation across grouped first-half steps | Every first-half path retains exactly one writable owner; editing one path, closing disclosures or navigating preserves all unrelated nested values and multiclass entries | `frontend/src/components/character/wizard/CharacterWizard.coverage.test.tsx` |
| UX-CORE-03 | Heading, description and label hierarchy | Each core section has one named heading/summary, concise helper copy, correctly associated native controls and no unlabeled icon-only or generic “new item” action | `frontend/src/components/character/wizard/CharacterWizard.test.tsx` |

### WP-3

| ID | What is exercised | Expected observable outcome | Target file |
|---|---|---|---|
| UX-DENSE-01 | Progressive grouping of equipment, treasure and spellcasting | Dense collections and technical fields are collapsed into reachable native disclosures with stable item summaries, while every canonical field and add/remove behavior remains available | `frontend/src/components/character/wizard/CharacterWizard.coverage.test.tsx` |
| UX-DENSE-02 | Nested collection disclosure, remove/add and save preservation | Expanding, collapsing, adding or removing an inventory/spell item never changes unrelated values; unknown slugs and metadata remain editable through the final complete save | `frontend/src/components/character/wizard/CharacterWizard.test.tsx` |

### WP-4

| ID | What is exercised | Expected observable outcome | Target file |
|---|---|---|---|
| UX-NARRATIVE-01 | Progressive grouping of story, assets and Record | Story, mounts, strongholds, nested facilities/retainers and technical Record fields remain reachable through named, optional-empty disclosures without a second draft | `frontend/src/components/character/wizard/CharacterWizard.coverage.test.tsx` |
| UX-NARRATIVE-02 | Asset/record disclosure and final save | Expanding or editing nested asset/record fields preserves all other values and final save emits one complete canonical object | `frontend/src/components/character/wizard/CharacterWizard.test.tsx` |

### WP-5

| ID | What is exercised | Expected observable outcome | Target file |
|---|---|---|---|
| UX-CATALOG-01 | Species, weapon, class and subclass loading/success/error/empty/unavailable/mismatch states | States remain distinct and announced; retry recovers supported catalogs; unknown selections are retained; unsupported domains never display invented facts or become disabled raw editors | `frontend/src/components/character/wizard/ConsequenceSelector.test.tsx` |
| UX-CATALOG-02 | Keyboard tile selection and explicit manual fallback | Tile buttons retain focus/pressed state; selecting patches only the documented canonical path; “Enter manually” or equivalent exposes the raw field without clearing an existing value | `frontend/src/components/character/wizard/CharacterWizard.test.tsx`, `frontend/src/components/character/wizard/ConsequenceTile.test.tsx` |
| UX-CATALOG-03 | Catalog failure without data loss | Failed/empty/unavailable catalogs keep navigation, raw editing, Cancel and final-only save usable; no request, API or consequence outside the existing catalog helpers is introduced | `frontend/src/components/character/CharacterCreator.test.tsx`, `frontend/src/components/character/wizard/catalogAdapters.test.ts` |

### WP-6

| ID | What is exercised | Expected observable outcome | Target file |
|---|---|---|---|
| UX-CSS-01 | Desktop shell hierarchy | At the supported desktop viewport, the progress rail and content form a stable multi-column shell with no page-level horizontal overflow; no mobile or tablet breakpoint is required | `frontend/src/styles/character-wizard.css.test.ts` |
| UX-CSS-02 | Progress, recovery, disclosure, collection and action visual states | Current/completed/upcoming progress, alert/recovery, selected catalog, open/closed details and sticky actions are distinguishable, token-based and visible in focus/disabled/reduced-motion states | `frontend/src/styles/character-wizard.css.test.ts`, `frontend/src/styles/consequence-tiles.css.test.ts` |
| UX-CSS-03 | CSS ownership and Figma-surface mapping | Stable hooks correspond one-for-one to `Builder Shell`, `Step Rail`, `Step Header`, `Section Card`, `Field Group`, `Catalog Selector`, `Consequence Tile`, `Collection Card`, `Recovery Banner` and `Action Bar`; no primitive/global system is duplicated | `frontend/src/styles/style-audit.test.ts` |

## 3. Work Packages

### WP-1: Guide navigation, focus and validation recovery in the controller

- **Code-writer:** React Developer
- **Files:** `frontend/src/components/character/wizard/CharacterWizard.tsx`, `frontend/src/components/character/wizard/characterWizardTypes.ts`, `frontend/src/components/character/wizard/CharacterWizard.test.tsx`, `frontend/src/components/character/CharacterCreator.test.tsx`
- **Inputs:** The controller clones one `Character` and owns step state, validation and save; `CharacterCreator` owns roster modes. Nine headings and `FIELD_OWNERSHIP` define ownership.
- **Outputs:** A guided shell with `Step n of 9`, progress semantics, step heading/help, navigation, final-only `Save character`, and focusable recovery.
- **Acceptance criteria:** Preserve one canonical draft and patch one owned path. Keep step names/order; Previous retains values and focuses the heading. Next validates its step; Record validates the complete object, retains data, and may return to the first invalid step. Recovery names the field/path, links to correction and announces without disrupting typing. Escape/Cancel discard and return to the roster. Progress buttons enforce the same validation; otherwise use non-controls. Pass UX-PROGRESS-01, UX-FOCUS-01 and UX-ERROR-01.
- **Patterns used/created:** accepted [PAT-ARCH-030](../patterns/architecture/PAT-ARCH-030-guided-canonical-character-sheet.md); none created.

### WP-2: Apply progressive disclosure to the core identity-to-combat steps

- **Code-writer:** React Developer
- **Files:** `frontend/src/components/character/wizard/characterWizardTypes.ts`, `frontend/src/components/character/wizard/steps/IdentityOriginStep.tsx`, `frontend/src/components/character/wizard/steps/ProgressionStep.tsx`, `frontend/src/components/character/wizard/steps/AbilitiesProficienciesStep.tsx`, `frontend/src/components/character/wizard/steps/CombatResourcesStep.tsx`, `frontend/src/components/character/wizard/CharacterWizard.test.tsx`, `frontend/src/components/character/wizard/CharacterWizard.coverage.test.tsx`
- **Inputs:** Each named step already renders the complete canonical fields assigned by `FIELD_OWNERSHIP`; raw fields and existing species/class catalogs are authoritative. HTML `<details>/<summary>` is available and no disclosure persistence is required.
- **Outputs:** A repeatable native disclosure/group contract for the guided shell, plus redesigned core-step markup with concise titles, descriptions and stable section hooks.
- **Acceptance criteria:** Present name/species, class/multiclass essentials, six ability scores and HP/conditions/movement first. Group related controls into named sections; put slugs, timestamps, mechanical IDs, alternate bonuses and dense map/resource metadata under clearly labeled reachable disclosures such as `Advanced identity details`, `Advanced proficiency details` or `Advanced resource details`. Catalog-first and raw/manual controls MUST remain in the same owned section, and an unsupported catalog MUST NOT replace its raw fields. Use native disclosure open state only for presentation; no React duplicate of character or disclosure data is allowed. Relabel values for humans (`HP`, `XP`, title case, units) without changing canonical paths, enums or bounds. Preserve all list/map add/remove operations, existing class/subclass tracks and complete round-trip equality. Add no calculations, defaults that infer rules, catalog request or field. Pass UX-CORE-01 through UX-CORE-03.
- **Patterns used/created:** accepted PAT-ARCH-030; none created.

### WP-3: Apply progressive disclosure to equipment and spellcasting

- **Code-writer:** React Developer
- **Files:** `frontend/src/components/character/wizard/characterWizardTypes.ts`, `frontend/src/components/character/wizard/steps/EquipmentTreasureStep.tsx`, `frontend/src/components/character/wizard/steps/SpellcastingStep.tsx`, `frontend/src/components/character/wizard/CharacterWizard.test.tsx`, `frontend/src/components/character/wizard/CharacterWizard.coverage.test.tsx`
- **Inputs:** Equipment and spellcasting already cover every path assigned to their `FIELD_OWNERSHIP` entries, including nested item, purse, slot and spell collections. The canonical draft and final-only save behavior remain controller-owned.
- **Outputs:** Summary-first collection cards and native disclosures for treasury, inventory item types, spell slots, pact slots and known spells.
- **Acceptance criteria:** Collapsed cards expose item/entry name plus useful existing facts (quantity, level, prepared state or count); expanding reveals all current fields. Add/remove controls remain explicit and associated with the collection. Repeating item records keep timestamps, IDs, slugs and special-type fields available under advanced disclosures, and unknown values remain unchanged. Spell pools and treasury retain exact nested shapes and validation bounds. No field is converted to text-only, removed, flattened, auto-generated or saved separately. Pass UX-DENSE-01 and UX-DENSE-02.
- **Patterns used/created:** accepted PAT-ARCH-030; none created.

### WP-4: Apply progressive disclosure to story, assets and Record

- **Code-writer:** React Developer
- **Files:** `frontend/src/components/character/wizard/steps/StoryStep.tsx`, `frontend/src/components/character/wizard/steps/AssetsStep.tsx`, `frontend/src/components/character/wizard/steps/RecordStep.tsx`, `frontend/src/components/character/wizard/CharacterWizard.test.tsx`, `frontend/src/components/character/wizard/CharacterWizard.coverage.test.tsx`
- **Inputs:** Story, Assets and Record already render all paths assigned to those steps, including nested stronghold treasury/facilities/retainers and top-level metadata. The canonical draft and final-only save behavior remain controller-owned.
- **Outputs:** Low-density story sections, summary-first asset cards and a readable Record metadata review using reachable native disclosures.
- **Acceptance criteria:** Story presents optional lists and long-form writing clearly with named empty states; asset cards summarize name, type and existing state while preserving all transport, treasury, facility and retainer fields. Record explains that ID/ruleset/timestamps are canonical metadata, permits their existing edits and is not a second confirmation or save model. Unknown values, add/remove behavior and every nested path remain unchanged and round-trip exactly. Pass UX-NARRATIVE-01 and UX-NARRATIVE-02.
- **Patterns used/created:** accepted PAT-ARCH-030; none created.

### WP-5: Make catalog fallback and recovery a clear guided interaction

- **Code-writer:** React Developer
- **Files:** `frontend/src/components/character/wizard/ConsequenceSelector.tsx`, `frontend/src/components/character/wizard/ConsequenceTile.tsx`, `frontend/src/components/character/wizard/catalogAdapters.ts`, `frontend/src/components/character/wizard/ConsequenceSelector.test.tsx`, `frontend/src/components/character/wizard/ConsequenceTile.test.tsx`, `frontend/src/components/character/wizard/CharacterWizard.test.tsx`, `frontend/src/components/character/wizard/catalogAdapters.test.ts`, `frontend/src/components/character/CharacterCreator.test.tsx`
- **Inputs:** Existing GETs and adapters supply species implications, weapon facts and accepted class/subclass catalog entries. Raw canonical editors already exist for every represented choice; unavailable, loading, error, empty, mismatch, retry and selected tile states exist.
- **Outputs:** A clearer catalog-manual selection pair with concise state copy, explicit retry/manual actions and stable accessible state hooks, without changing truthful catalog sources or saved paths.
- **Acceptance criteria:** Preserve loading, success, empty, error, no-parent/no-matching and unavailable distinctions. A supported catalog failure exposes Retry and a reachable manual editor; an unavailable domain explains that consequences are not represented and does not imply a backend request. Keep an existing unknown slug selected in the raw field and show mismatch/recovery without silently clearing it. Every tile remains a native button with factual label/consequences/provenance and `aria-pressed`; keyboard activation and focus persist. Species and item/class selection patches only its existing canonical path(s); class/subclass selection never grants a feature, changes HP/proficiency, or replaces another multiclass track. Do not add endpoints, dependencies, generated prose, hardcoded consequences or separate selection state. Pass UX-CATALOG-01 through UX-CATALOG-03.
- **Patterns used/created:** accepted PAT-ARCH-030 and [PAT-ARCH-006](../patterns/architecture/PAT-ARCH-006-curated-reference-data.md), unchanged; none created.

### WP-6: Style the redesign and encode the responsive Figma handoff

- **Code-writer:** CSS Developer
- **Files:** `frontend/src/styles/character-wizard.css`, `frontend/src/styles/consequence-tiles.css`, `frontend/src/styles/character-creator.css`, `frontend/src/index.css`, `frontend/src/styles/character-wizard.css.test.ts`, `frontend/src/styles/consequence-tiles.css.test.ts`, `frontend/src/styles/style-audit.test.ts`
- **Inputs:** The React surfaces supply stable shell/progress/recovery, section/disclosure/collection and catalog-state hooks described by this spec. Existing tokens, fonts, cascade layers, modal controls and responsive owners are authoritative.
- **Outputs:** Token-only component CSS plus source-audit tests; its Figma-to-code contract is `Builder Shell` → `.character-wizard`; `Step Rail` → `.wizard-steps`; `Step Header` → `[data-wizard-heading]`; `Section Card`/`Field Group` → `.wizard-section`/`.wizard-step-fields`; `Collection Card` → `.wizard-collection-item`; `Catalog Selector`/`Consequence Tile` → their existing classes; `Recovery Banner` → wizard alert; `Action Bar` → `.character-wizard > .modal-actions`.
- **Acceptance criteria:** This is a desktop-native application: use a left progress rail (about 14rem) and a multi-column main workspace where readable; do not add tablet/mobile layouts or breakpoint work. Use existing color, surface, spacing, radius, typography, shadow, focus, motion and semantic danger tokens; no new hex values. Open/closed disclosures, progress status, selected/error/unavailable states and disabled controls MUST have non-color cues. Respect reduced motion and avoid page-level overflow, fixed-width hacks, `!important`, inline style, duplicate primitive/button/modal rules or new stylesheet/import layers. Pass UX-CSS-01 through UX-CSS-03.
- **Patterns used/created:** accepted PAT-ARCH-030; existing CSS component-layer ownership; none created.

## 4. Other Details (at most ten lines)

- **Figma handoff:** WP-6 maps `DWz0DJgeuECozc1O0QgfnG / Guided Concept — Character Builder` to the React and CSS surfaces; the prior MVP remains reference-only.
- **Risks:** Progressive disclosure can conceal canonical coverage or make an error unreachable; exhaustive ownership tests, `data-character-path` access and recovery focus tests are release gates.
- **Rollback plan:** Revert the six frontend packages together; all changes are reversible presentation/interaction changes with no persisted migration, API or schema rollback.
- **Patterns applied/created:** accepted PAT-ARCH-030 and unchanged PAT-ARCH-006; no new pattern. ADR-0059 remains the governing architecture; no ADR is created for REQ-0090.
- **Non-goals:** Editing Figma or production code in this stage; backend/model/schema/catalog/API work; rules calculations or automatic grants; flattened/parallel draft state; new dependencies; broader playboard redesign; production/mobile hardening.
