---
id: SPEC-0077
requirement: REQ-0086
adr: ADR-0058
status: draft
date: 2026-12-13
---

# Canonical character creator and focused polish

## 1. Requirement

[REQ-0086](../requirements/LOG.md#req-0086); [ADR-0058](../adr/0058-canonical-frontend-character-shape.md) (proposed).

- Use one frontend `Character` matching the current backend read/request object: nested `identity`, `progression`, `hit_points`, and long-name `abilities`, plus the complete remaining fields.
- Align creation, local storage, display, combat updates, both roster surfaces, campaign entry, documents, and session creation; preserve fields the creator does not edit.
- Species selection uses the existing catalog API/browser and stores `identity.species_slug`; class assistance uses the existing in-component suggestions and stores the primary class in `progression.classes`.
- Keep polish limited to creator UX/layout and existing catalog-assisted species/class selection; reuse current surfaces and CSS before adding anything.
- This is frontend-only. Do not add backend routes, legacy field aliases, shape adapters, migrations, or localStorage compatibility for flat records.

## 2. Test Spec

Write each package's tests first, observe the intended failures, then implement and rerun that package. Use Vitest/jsdom and the existing React harness. Run `npm run test` and `npm run build` from `frontend/`. Tests must use synthetic complete canonical records, inspect public component/API/storage behavior, and reject flat-only fixtures or a second client domain shape.

### WP-1

| ID | What is exercised | Expected observable outcome | Target file |
|---|---|---|---|
| CHARACTER-SHAPE-01 | Create, normalize, round-trip, document, and parse a complete canonical character | Identity/progression/HP/long-name abilities remain nested and every unedited field survives; no top-level `name`, `lineage`, `charClass`, `level`, `hpCurrent`, `hpMax`, `STR`..`CHA`, or convenience duplicate is introduced | `frontend/src/lib/character.audit.test.ts` |
| CHARACTER-STORE-01 | Save/load valid canonical roster records and encounter flat or malformed JSON | Valid records round-trip unchanged; flat and malformed records are ignored, no `vox.character` migration or alias occurs, and active resolution falls back without synthesizing a legacy shape | `frontend/src/lib/roster.test.ts` (new) |
| CHARACTER-DOC-01 | Create, revise, serialize, parse, and derive a library entry/document session snapshot | The embedded character and returned snapshot are the same complete nested type, display summaries are derived from canonical paths, and invalid documents reject without field coercion | `frontend/src/lib/character.audit.test.ts` |
| CHARACTER-API-01 | Create a session or campaign prompt with a canonical character | JSON contains the canonical object unchanged under `character`; no mapper/adapter or flattened request fields run; request and read TypeScript types remain one canonical shape | `frontend/src/lib/api.test.ts` |

### WP-2

| ID | What is exercised | Expected observable outcome | Target file |
|---|---|---|---|
| CHARACTER-CALLERS-01 | Render the rail, backend roster inspector, and campaign modal from canonical records | Names, primary class/total level, species display, HP, AC, abilities, and conditions derive from canonical paths and preserve empty optional values correctly | `frontend/src/components/character/CharacterRosterModal.test.tsx`, `frontend/src/components/NewCampaignModal.test.tsx` (new tests in existing files), `frontend/src/App.characterRoster.test.tsx` |
| CHARACTER-CALLERS-02 | Add/start/update the linked combat participant and receive an HP/condition update | Encounter payloads use `identity.name` and `hit_points`; the active local character is updated by nested immutable patches without deleting unrelated character fields | `frontend/src/components/CombatTracker.test.tsx` (new), `frontend/src/App.characterRoster.test.tsx` |
| CHARACTER-CALLERS-03 | Restore, save/select/delete, bootstrap a session, and start a new campaign from App with canonical storage | Every caller passes or persists the same complete canonical object; startup and new-session bodies are nested; placeholder and missing active records are never sent as a legacy character | `frontend/src/App.characterRoster.test.tsx`, `frontend/src/App.newCampaign.test.tsx` |

### WP-3

| ID | What is exercised | Expected observable outcome | Target file |
|---|---|---|---|
| CREATOR-01 | Open the builder and edit a loaded complete record, including nested identity, primary class/level, current/maximum HP, AC, abilities, and conditions | Controls patch only their owned nested paths; save emits one complete canonical object, retains unrelated fields by value, and keeps `current <= maximum` under the existing bounds | `frontend/src/components/character/CharacterCreator.test.tsx` |
| CREATOR-02 | Fetch species, choose a base-species chip, and choose an entry in the existing browser | Selection updates `identity.species_slug` and displayed identity consistently, closes the browser as required, survives editor re-render, and makes no new catalog request surface | `frontend/src/components/character/CharacterCreator.test.tsx` |
| CREATOR-03 | Enter/select a class with the existing suggestions for a new or loaded hero | The primary `progression.classes` entry stores the canonical lower-case slug with its level, while the visible label remains usable; non-primary/unrelated progression data is preserved on save | `frontend/src/components/character/CharacterCreator.test.tsx` |
| CREATOR-04 | Exercise loading, empty, failed species states, Escape, roster/editor transitions, and save/delete callbacks | The builder exposes distinct usable states, keeps existing focus/escape behavior, does not infer a species from or accept a flat saved shape, and navigation/callback behavior remains testable without storage or API shims | `frontend/src/components/character/CharacterCreator.test.tsx` |

### WP-4

| ID | What is exercised | Expected observable outcome | Target file |
|---|---|---|---|
| CREATOR-CSS-01 | Inspect owned creator, roster, species, modal, and responsive styles after layout polish | Existing surfaces cover the change; only narrowly necessary selectors/layout overrides are added, no duplicate control/overlay/button system is introduced, and no new stylesheet is required unless the audit proves one existing owner cannot contain the rule | `frontend/src/styles/style-audit.test.ts` |
| CREATOR-CSS-02 | Inspect responsive ownership for creator states and the completed semantic class hooks | Narrow-width rules cover roster rows, form fields, catalog choices, browser, action footer, and abilities without horizontal-width fixes or `!important`; existing selected/loading/disabled/focus hooks remain owned by the established component CSS | `frontend/src/styles/style-audit.test.ts` |

## 3. Work Packages

### WP-1: Establish the canonical frontend character contract and storage

- **Code-writer:** React Developer
- **Files:** `frontend/src/types.ts`, `frontend/src/lib/character.ts`, `frontend/src/lib/roster.ts`, `frontend/src/lib/api.ts`, `frontend/src/lib/characterDocument.ts`, `frontend/src/lib/sessionCharacter.ts`, `frontend/src/lib/character.audit.test.ts`, `frontend/src/lib/roster.test.ts` (new), `frontend/src/lib/api.test.ts`
- **Inputs:** `types.ts::CharacterResp` already describes the complete backend Character; the backend accepts that same nested object for character reads and session/campaign requests. `getSpecies` and all existing API error/base/token helpers remain available.
- **Outputs:** One canonical `Character` type and complete default/factory/normalization helpers; canonical-only roster and document behavior; direct session/campaign payload serialization; tests for this package.
- **Acceptance criteria:** Remove the flat `Character` interface and flat `CharacterIn`; derive the app type from the complete read shape without dropping fields. New characters must be complete valid nested objects, and normalization must preserve unknown/unedited canonical fields while enforcing existing backend bounds. Use `identity.name`, `identity.species_slug`, `hit_points.current/maximum`, `progression.classes`, and long-name ability keys throughout these libraries. `saveRoster`, `loadRoster`, upsert, active lookup, and sendability operate on canonical objects only. Ignore invalid/flat `vox.characters` entries and leave/remove the obsolete `vox.character` path without migration, coercion, aliases, or dual reads. Character documents embed the canonical type, and `createSessionCharacterSnapshot` returns that character rather than projecting it to a legacy shape. `createSession` and campaign prompt typing send the canonical object unchanged. Do not add backend files or a new frontend fetch. Pass CHARACTER-SHAPE-01 through CHARACTER-API-01.
- **Patterns used/created:** [PAT-ARCH-005](../patterns/architecture/PAT-ARCH-005-http-api-contract.md) (unchanged), [PAT-ARCH-026](../patterns/architecture/PAT-ARCH-026-canonical-shared-shape.md) (unchanged); none created.

### WP-2: Align display, combat, roster, campaign, and App callers

- **Code-writer:** React Developer
- **Files:** `frontend/src/components/character/CharacterPanel.tsx`, `frontend/src/components/CombatTracker.tsx`, `frontend/src/components/character/CharacterRosterModal.tsx`, `frontend/src/components/NewCampaignModal.tsx`, `frontend/src/App.tsx`, `frontend/src/components/character/CharacterRosterModal.test.tsx`, `frontend/src/components/NewCampaignModal.test.tsx`, `frontend/src/components/CombatTracker.test.tsx` (new), `frontend/src/App.characterRoster.test.tsx`, `frontend/src/App.newCampaign.test.tsx`
- **Inputs:** The canonical `Character` type, complete factory/default, canonical roster helpers, and direct request serialization exist as specified by CHARACTER-SHAPE-01 through CHARACTER-API-01. Existing backend roster reads already return `CharacterResp`; current component identities and callbacks remain usable.
- **Outputs:** All named production callers read/write canonical nested paths; test fixtures and integration tests use full nested records; combat patches preserve the full record.
- **Acceptance criteria:** Replace every flat consumer with a canonical path: `identity.name/species_slug`, first `progression.classes` entry for primary class, sum of class levels or the existing canonical helper for displayed level, `hit_points.current/maximum`, and `abilities.strength` etc. The local and backend roster may retain distinct persistence/read-only behavior but must present the same canonical fields. App save/select/delete, active fallback, bootstrap, new campaign, prompt generation, and session creation must pass canonical objects without mapping or shape checks. Combat participant creation reads canonical name/HP/conditions and `onCharacterUpdate` updates `hit_points.current` plus conditions immutably, retaining all other fields. Keep the read-only backend roster's one-GET/no-storage behavior and the established playboard/session behavior. No stale flat alias, migration branch, request adapter, backend change, or duplicate summary field is permitted. Pass CHARACTER-CALLERS-01 through CHARACTER-CALLERS-03.
- **Patterns used/created:** PAT-ARCH-005 and PAT-ARCH-026, unchanged; none created.

### WP-3: Define canonical creator behavior and catalog assistance

- **Code-writer:** React Developer
- **Files:** `frontend/src/components/character/CharacterCreator.tsx`, `frontend/src/components/character/CharacterCreator.test.tsx` (new)
- **Inputs:** `CharacterCreator` receives a canonical `Character[]`, complete canonical records from `newCharacter`, and existing `getSpecies`/`SpeciesBrowser` APIs. No character is flattened before entry; the existing class suggestion list is the only class-assistance data source.
- **Outputs:** Test-first creator state and controls that edit nested canonical paths, catalog-assisted species and class selection, and clear loading/error/editor behavior.
- **Acceptance criteria:** Clone the supplied record for editing and patch `identity`, the primary class entry in `progression.classes`, `hit_points`, abilities, AC, and conditions without rebuilding or dropping untouched fields. New heroes use a valid canonical default and a primary class entry only when the user supplies a class; loaded records with multiple classes preserve non-primary entries. Species chips and `SpeciesBrowser` selections set `identity.species_slug`; display names may be derived from existing catalog entries but no parallel lineage field is stored. The existing species GET is the catalog boundary; browse, retry/load failure/empty behavior and Escape remain accessible. Class datalist suggestions map labels to canonical slugs and do not add a class endpoint or reference route. Save emits the complete canonical object once, cancel/roster navigation does not persist, existing active/roster selection behavior remains intact, and flat input cannot be recognized through fallback fields. Preserve full nested data during normalization and use the existing form semantics. Pass CREATOR-01 through CREATOR-04.
- **Patterns used/created:** PAT-ARCH-005 and PAT-ARCH-026, unchanged; none created.

### WP-4: Polish creator layout using the existing CSS system

- **Code-writer:** CSS Developer
- **Files:** `frontend/src/styles/character-creator.css`, `frontend/src/styles/components/roster.css`, `frontend/src/styles/species-browser.css`, `frontend/src/styles/responsive.css`, `frontend/src/styles/style-audit.test.ts`
- **Inputs:** WP-3 supplies stable accessible creator/catalog markup and existing semantic class hooks; current modal, form-field, roster, species, button, token, component, and responsive layers already load from `frontend/src/index.css`.
- **Outputs:** The smallest CSS adjustments needed for readable two-column-to-single-column creator layout, roster density, species/class assistance, footer/accessibility states, and responsive behavior; focused source audit coverage.
- **Acceptance criteria:** First reuse or extend existing rules in the listed owned files and preserve current token, primitive, modal, cascade-layer, focus, selected, disabled, hover, and reduced-motion behavior. Do not add a new stylesheet, redesign the playboard, duplicate button/input/modal primitives, add inline styling, use new dependencies, or solve React behavior in CSS. Add a selector only for an observable layout problem or state that existing selectors cannot express; prefer container-owned grid/flex and current breakpoint conventions. Keep narrow widths free of horizontal overflow and action/footer controls reachable, while wide layouts remain within the existing modal bounds. Add source assertions that guard the chosen ownership/order and prevent a generic new styling system. Pass CREATOR-CSS-01 and CREATOR-CSS-02.
- **Patterns used/created:** PAT-ARCH-005 and PAT-ARCH-026 are unaffected; existing CSS layers are used unchanged; none created.

## 4. Other Details (at most ten lines)

- **Risks:** Broad consumers can silently retain one flat path; test a source-wide absence of named flat fields and verify full-record preservation.
- **Risks:** `identity.species_slug` may not equal a display label; derive labels from the existing catalog at render/edit time and never persist an alias.
- **Rollback plan:** Revert frontend type, tests, caller, creator, and CSS changes together; no persisted-data or backend rollback is available or needed.
- **Patterns applied/created:** PAT-ARCH-005 and PAT-ARCH-026 unchanged; no pattern changes or new patterns.
- **Non-goals:** Backend schemas/routes/data migrations, new class/reference APIs, broad design-system redesign, new dependencies, legacy flat/localStorage support, or polish outside creator/roster/catalog surfaces.
