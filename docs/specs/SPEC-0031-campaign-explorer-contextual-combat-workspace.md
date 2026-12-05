---
id: SPEC-0031
requirement: REQ-0042
adr: ADR-0026
status: accepted
date: 2026-12-05
---

# Campaign Explorer tree and contextual combat workspace

## 1. Requirement

[REQ-0042](../requirements/LOG.md#req-0042); [ADR-0026](../adr/0026-campaign-explorer-tree-information-architecture.md) (accepted).

- One Campaign Explorer controller MUST remain mounted below the stable
  `game-tools` identity; virtual folders, selection, expansion, and scroll state
  belong to that controller rather than to a contextual content pane.
- Entity leaves MUST derive from `WorldEntity[]`, group dynamically by `kind`,
  carry `status` as metadata/filter state, and omit rejected entities by default.
- Standalone campaign notes MUST use one additive SQLite table and minimal CRUD
  through the existing `WorldStore`; `WorldEntity.notes` remains entity lore.
- Rules and creatures MUST be browsed from their loaded `reference` catalogs
  through read-only APIs; slash tools remain separate composer actions.
- Active/manual combat MAY fill the available rail viewport without remounting
  the Explorer; PAT-ARCH-016 identity/order remains in force and PAT-ARCH-017
  is accepted and is the governing explorer/workspace convention.

## 2. Test Spec

PAT-ARCH-017 is accepted, and all four work packages below are approved for
execution; this spec is finalized in canonical pre-implementation state.
Backend tests are offline and use the existing `:memory:`/temporary-file store
fixtures. Frontend tests follow the repository's source-contract style and run a
production build. At minimum run the listed focused pytest files, `npm run build`
from `frontend`, and
`./venv-dnd-server/bin/python scripts/spec_slice.py SPEC-0031 --list`; the last
command MUST list WP-1 through WP-4 exactly once.

### WP-1: Explorer data/navigation

| ID | Exercise | Expected outcome | Target |
|---|---|---|---|
| T-1.1 | One stable root | `App` keeps the `game-tools`/`Game Tools` identity and renders exactly one Campaign Explorer controller with `campaign-explorer` identity while preserving table/hero/tools contracts | `tests/test_campaign_explorer.py` |
| T-1.2 | Typed entity grouping | The pure navigation builder emits a discriminated node list grouped by each present `WorldEntity.kind`, uses `entity:<id>` keys, rejects `status=rejected` by default, and preserves status as leaf metadata | `tests/test_campaign_explorer.py` |
| T-1.3 | Navigation behavior | Tree controls expose `role="tree"`, `aria-expanded`, stable selection, and a search filter; selecting an entity opens that id in World Builder and a missing focus id falls back to its list view | `tests/test_campaign_explorer.py` |
| T-1.4 | Build/zone gate | Frontend compilation and the existing playboard zone tests remain green | `tests/test_campaign_explorer.py`, `tests/test_playboard_zones.py` |

### WP-2: Persisted notes and rules/reference browsing

| ID | Exercise | Expected outcome | Target |
|---|---|---|---|
| T-2.1 | Additive note migration | Fresh stores and v6 file stores reach version 7, contain only the six specified `campaign_notes` columns, preserve existing rows, and reopen idempotently | `tests/test_campaign_notes_store.py`, `tests/test_store_migration.py` |
| T-2.2 | Note store contract | Create/get/list/update/delete round trips, scopes by session, orders by `updated_at DESC, id ASC`, returns fresh values, and raises for unknown sessions/notes or non-editable fields | `tests/test_campaign_notes_store.py` |
| T-2.3 | Note HTTP contract | Authenticated note collection/item CRUD has the specified envelopes, limits, UTC timestamps, 404/422 behavior, and live `/openapi.json` models; unauthenticated requests return 401 | `tests/test_campaign_notes_api.py` |
| T-2.4 | Reference HTTP contract | GET returns loaded Rule/Creature models under `rules`/`creatures`, POST is 405, empty lists return 200, and missing catalogs return 503 without persistence | `tests/test_campaign_reference_api.py` |
| T-2.5 | Explorer asset wiring | Notes are fetched, searched, reloaded, selected, and saved through the CRUD API; real `Rules & Reference`/Rules/Creatures nodes open browsable in-rail views from GET routes, not slash dispatch | `tests/test_campaign_explorer.py` |
| T-2.6 | Contract/build gate | Note/reference frontend types compile, the OpenAPI assertions pass, and `tests/test_patterns.py` remains green | `tests/test_campaign_explorer.py`, `tests/test_patterns.py` |

### WP-3: Contextual combat mode

| ID | Exercise | Expected outcome | Target |
|---|---|---|---|
| T-3.1 | Active-state reporting | `CombatTracker` reports `true` from a loaded or newly started encounter and `false` when it becomes absent/ended, while existing participant/turn/hero behavior remains | `tests/test_campaign_explorer.py` |
| T-3.2 | Context transition | Manual open or an active encounter selects combat; inactive default selects Explorer; Back appears only while manually opened and inactive | `tests/test_campaign_explorer.py` |
| T-3.3 | Retained identity/state | Explorer and combat are both continuously mounted in the same Game Tools workspace; hiding combat/explorer does not replace the controller or clear selection, expansion, or tree scroll state | `tests/test_campaign_explorer.py` |
| T-3.4 | Full-height regression | Combat fills the flexible rail content area, the `48vh` cap is absent, narrow zone order remains unchanged, and the production build succeeds | `tests/test_campaign_explorer.py`, `tests/test_playboard_zones.py` |

### WP-4: Visual polish, accessibility, compact density

| ID | Exercise | Expected outcome | Target |
|---|---|---|---|
| T-4.1 | Compact density | Explorer rows use 1.75rem minimum height, restrained 0.2rem/0.45rem padding, no duplicate oversized quick-action tray, and long names truncate without widening the rail | `tests/test_campaign_explorer.py` |
| T-4.2 | Keyboard/accessibility | Native controls remain focusable only in the visible context; `:focus-visible` is explicit; tree state, current selection, loading/error status, and controls have accessible names | `tests/test_campaign_explorer.py` |
| T-4.3 | Overflow/responsive gate | Explorer, reference, note editor, and combat have independent internal overflow in short viewports; 1080px-and-below source order remains table/hero/tools; build and existing tests pass | `tests/test_campaign_explorer.py`, `tests/test_playboard_zones.py` |

## 3. Work Packages

### WP-1: Explorer data/navigation

- **Files:** `frontend/src/lib/campaignExplorer.ts` (new),
  `frontend/src/components/CampaignExplorer.tsx` (new),
  `frontend/src/components/WorldBuilderModal.tsx`, `frontend/src/App.tsx`,
  `tests/test_campaign_explorer.py` (new), `tests/test_playboard_zones.py`.
- **Inputs:** `WorldEntity[]` is already loaded/refreshed by `App`; entity
  kinds/statuses are in `frontend/src/types.ts`; `WorldBuilderModal` owns the
  existing entity edit form. The stable playboard identity is
  `id="game-tools"`/`aria-label="Game Tools"` with table/hero/tools source order.
- **Outputs:** A pure builder for a discriminated node model and its search/
  grouping helpers; one mounted `<CampaignExplorer>` controller under Game
  Tools; dynamic kind sections, `entity:<id>` leaves, status metadata, and
  rejected-item opt-out; controller-owned selection/expansion/search state; and
  a `focusEntityId` contract that opens the matching World Builder edit form.
  Entity selection updates navigation before opening the modal.
- **Acceptance criteria:** All WP-1 tests MUST pass. The controller MUST exist
  exactly once and MUST not be conditionally swapped with another root.
  Non-rejected entities with the same kind MUST appear under one dynamic
  section; `pending`, `canon`, and search state MUST not be separate persisted
  hierarchies. Rejected entities MUST be absent unless an explicit filter is
  enabled. A click/focus action with a known id opens that entity's edit form;
  an unknown/stale id leaves the normal list usable and clears stale focus.
  No tree hierarchy table, `parent_id`, persisted path/order, duplicate region,
  or new roll/attack launcher MAY be added.
- **Patterns used/created:** accepted
  [PAT-ARCH-014](../patterns/architecture/PAT-ARCH-014-client-derived-display-marks.md)
  and [PAT-ARCH-016](../patterns/architecture/PAT-ARCH-016-stable-semantic-playboard-zones.md);
  [PAT-ARCH-017](../patterns/architecture/PAT-ARCH-017-persistent-explorer-contextual-workspaces.md)
  is human-accepted and applied; WP-1 is approved for execution.

### WP-2: Persisted notes and rules/reference browsing

- **Files:** `app/services/repos.py`, `app/type_defs.py`,
  `app/schemas/world.py`, `app/api/v1/world.py`, `app/schemas/v1.py`,
  `app/api/v1/reference.py`, `frontend/src/types.ts`, `frontend/src/lib/api.ts`,
  `frontend/src/lib/campaignExplorer.ts`,
  `frontend/src/components/CampaignExplorer.tsx`,
  `frontend/src/components/CampaignNoteEditor.tsx` (new),
  `frontend/src/components/ReferenceBrowser.tsx` (new),
  `tests/test_campaign_notes_store.py` (new),
  `tests/test_campaign_notes_api.py` (new),
  `tests/test_campaign_reference_api.py` (new),
  `tests/test_store_migration.py`, `tests/test_campaign_explorer.py`,
  `tests/test_patterns.py`.
- **Inputs:** `SqliteSessionStore` is the shared session/world store and
  currently ends at migration version 6. `build_services` already exposes the
  loaded `reference["rules"]` and `reference["creatures"]` as pydantic models.
  `CampaignExplorer.tsx` and `campaignExplorer.ts` already own typed entity
  selection/search/navigation state; existing `WorldEntity.notes` is not the
  standalone note source.
- **Outputs:** Migration 7 table
  `campaign_notes(id TEXT PRIMARY KEY, session_id TEXT NOT NULL REFERENCES
  sessions(id), title TEXT NOT NULL, content TEXT NOT NULL, created_at TEXT NOT
  NULL, updated_at TEXT NOT NULL)` and only the `WorldStore` methods
  create/get/list/update/delete needed by CRUD. Request models MUST forbid extra
  fields, use title 1..120 and content 0..16384, reject explicit null on patch,
  and emit aware-UTC responses. Under authenticated
  `/api/v1/world/notes`, provide GET list by required `session_id`, POST, and
  GET/PATCH/DELETE by `{note_id}`. List responses MUST be
  `{"notes":[...]}`; item responses are the note model. Add read-only
  unauthenticated named envelopes GET `/api/v1/reference/rules` and
  `/creatures` using the loaded models. Add frontend note CRUD and reference
  fetches/types; expose Notes and `Rules & Reference` as stable explorer
  sections, real in-rail note editing and searchable rule/creature detail views.
- **Acceptance criteria:** All WP-2 tests MUST pass. A note MUST survive store
  close/reopen and belong to an existing session; changing its title/content
  MUST preserve id/session/created timestamp and refresh updated timestamp.
  API 404/401/422 and route methods MUST be observable, and live OpenAPI MUST
  expose note and reference routes/models. No checked-in OpenAPI snapshot
  exists, so the live contract only is required. Reference routes MUST return
  fresh pydantic serialization from the loaded catalogs, never read JSON into a
  request handler or write rules/creatures/notes into another reference table.
  Notes MUST remain nodes and searchable selection after reload; after a
  successful save/delete the controller MUST reconcile selection. Reference
  browsing MUST NOT call `/rules` or `/monster`, send composer text, or create a
  duplicate slash launcher. Catalog load failures surface 503/retry UI.
- **Patterns used/created:** accepted
  [PAT-ARCH-002](../patterns/architecture/PAT-ARCH-002-stdlib-sqlite-store.md),
  [PAT-ARCH-005](../patterns/architecture/PAT-ARCH-005-http-api-contract.md),
  [PAT-ARCH-006](../patterns/architecture/PAT-ARCH-006-reference-data-file-canonical.md),
  [PAT-ARCH-008](../patterns/architecture/PAT-ARCH-008-sqlite-migration-ladder.md);
  PAT-ARCH-017 is accepted.

### WP-3: Contextual combat mode

- **Files:** `frontend/src/components/CombatTracker.tsx`,
  `frontend/src/components/CampaignExplorer.tsx`, `frontend/src/App.tsx`,
  `frontend/src/index.css`, `tests/test_campaign_explorer.py`,
  `tests/test_playboard_zones.py`.
- **Inputs:** `CombatTracker` already persists encounter state by session and
  has setup/active views. Campaign Explorer's single controller owns selection,
  expansion, search, and scroll state. Game Tools has a flexible content
  viewport, and PAT-ARCH-016 identities/source order are current.
- **Outputs:** Optional `onActiveChange(active)` on `CombatTracker`;
  `App`-owned `combatRequested` and `combatActive` state; a Combat entry point in
  Explorer; one mode switch between Explorer and combat using `hidden` rather
  than conditional remounting; automatic combat selection for an active
  encounter; and an inactive-only “Back to Campaign Explorer” control.
- **Acceptance criteria:** WP-3 tests MUST pass. The callback MUST emit false on
  no encounter/load reset/end and true when an encounter is loaded or started,
  without changing participant, HP, condition, turn, or hero synchronization.
  Default mode with no active encounter MUST be Explorer; active encounter MUST
  always select combat, including after refresh. Manual combat MAY be entered
  only when inactive and MAY return with Back. The Explorer component instance,
  node keys, selected node, expanded sets, and scroll container MUST remain in
  the DOM across switches. `id="game-tools"`, its label/heading, and existing
  narrow/desktop placement MUST remain unchanged. The active combat workspace
  MUST consume the flexible content height and have no `48vh` cap.
- **Patterns used/created:** accepted PAT-ARCH-016 and PAT-ARCH-017.

### WP-4: Visual polish, accessibility, compact density

- **Files:** `frontend/src/index.css`,
  `frontend/src/components/CampaignExplorer.tsx`,
  `frontend/src/components/CampaignNoteEditor.tsx`,
  `frontend/src/components/ReferenceBrowser.tsx`,
  `frontend/src/components/CombatTracker.tsx`,
  `frontend/src/App.tsx`, `tests/test_campaign_explorer.py`,
  `tests/test_playboard_zones.py`, `tests/test_patterns.py`.
- **Inputs:** `CampaignExplorer.tsx` is one mounted controller; note editor/reference
  components provide in-rail views; `CombatTracker` can switch with the
  Explorer without remounting. No additional component library is available.
- **Outputs:** VS Code-like compact tree/list treatment; 1.75rem minimum rows;
  0.2rem vertical/0.45rem horizontal control padding; truncation and bounded
  overflow; explicit `:focus-visible`; accessible labels/current state for
  nodes and native buttons for selection/actions; loading/error/empty status;
  independent overflow for every in-rail view; and final responsive checks.
- **Acceptance criteria:** WP-4 tests MUST pass. Short and narrow viewports MUST
  keep Game Tools usable through internal scrolling, with no page-axis
  horizontal overflow or clipped focus ring. Hidden contexts MUST expose no
  focusable controls; keyboard focus MUST enter visible controls in DOM order.
  Tree expansion, current selection, busy/error state, back/close actions, and
  icon-only actions MUST have readable accessible names. Density changes MUST
  not restore duplicate roll/attack shortcuts, obscure the Game Tools identity,
  or alter PAT-ARCH-016 source/grid order. Run `cd frontend && npm run build`,
  focused pytest, `tests/test_playboard_zones.py`, `tests/test_patterns.py`, and
  the SPEC-0031 slice command from the Test Spec intro.
- **Patterns used/created:** accepted PAT-ARCH-016 and PAT-ARCH-017; the latter
  is the basis for retained visual workspaces.

## 4. Other Details

- **Risks:** A hidden pane can leak focus or scroll; note reload can invalidate selection; large catalog lists can expose slow rendering—tests and internal overflow guard these.
- **Rollback:** Revert WP-4 through WP-1 in reverse; keep version-7 table/data intact on an application rollback because old code safely ignores additive columns/tables.
- **Patterns applied:** PAT-ARCH-002/005/006/008/014/016 are accepted.
- **Patterns created:** PAT-ARCH-017 is human-accepted; SPEC-0031 and WP-1 through
  WP-4 are approved for execution.
- **Non-goals:** Persisted folders/order/paths, universal tree storage, duplicated
  reference copies, rich-text/collaboration, replacement of slash tools, or feature
  implementation during this documentation synchronization.
