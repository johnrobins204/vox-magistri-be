---
id: SPEC-0035
requirement: REQ-0046
adr: ADR-0029
status: draft
date: 2026-12-05
---

# Narration entity cards: accessible overlays over existing world mentions

## 1. Requirement

[REQ-0046](../requirements/LOG.md#req-0046). [ADR-0029](../adr/0029-narration-entity-cards.md)
is linked as **proposed**; this spec does not accept it or
[PAT-ARCH-019](../patterns/architecture/PAT-ARCH-019-contextual-entity-cards.md).

- Reuse the `WorldEntity[]` already owned by `App` and the matched entity returned
  by `segmentText`; add no request, cache, store, schema, or API.
- Use one transient, non-modal card in `NarrativeLog`. Hover and keyboard focus
  open it; deliberate activation, not inspection, may open World Builder.
- Keep canon and pending marks visible with their current solid/dashed treatment;
  rejected rows remain unmarked. Mark inspection does not change Explorer selection.
- Dismiss by Escape, close button, outside pointer action, or focus leaving the
  trigger/card; Escape and close restore focus. No focus trap is created.
- Reuse existing text-selection and World Builder flows: marked text is not offered
  as a new manual pin, while unmarked text retains the current pin action.

## 2. Test Spec

Write tests before production changes. Run `cd frontend && npm test --
EntityCard.test.tsx NarrationEntityCards.test.tsx`, focused Python contracts, and
`cd frontend && npm run build`. DOM geometry and focus behavior MUST also receive
the listed manual browser check at desktop and narrow viewport sizes.

### WP-1: Present the entity read model and calculate card placement

| ID | Exercises | Expected observable outcome | Target file |
|---|---|---|---|
| T-1.1 | Canon and pending `WorldEntity` render data | The card exposes human-readable kind, status, name, aliases, and full lore notes; evidence, ids, timestamps, and session scope are absent | `frontend/src/components/EntityCard.test.tsx` |
| T-1.2 | Empty aliases and notes | “No aliases” and “No lore notes” are visible; the remaining fields still render | `frontend/src/components/EntityCard.test.tsx` |
| T-1.3 | Trigger/card geometry near viewport edges | Placement remains inside an 8px gutter, sits above when space permits, flips below otherwise, and clamps horizontally without moving the page | `frontend/src/components/EntityCard.test.tsx` |
| T-1.4 | Accessible non-modal card contract | The labelled region has a close control, no `aria-modal` or focus trap attributes, and the production module imports no transport/store | `frontend/src/components/EntityCard.test.tsx` |

### WP-2: Add one accessible hover/focus card to narration marks

| ID | Exercises | Expected observable outcome | Target file |
|---|---|---|---|
| T-2.1 | Pointer hover, keyboard focus, and touch/keyboard activation | A matching trigger opens exactly one card carrying that mark's loaded entity; the trigger is reachable and has accurate `aria-controls`/`aria-expanded` state | `frontend/src/components/NarrationEntityCards.test.tsx` |
| T-2.2 | Moving among repeated entity marks | At most one card exists in the log, and the visible card changes to the active mark without duplicate requests or component-local entity fetches | `frontend/src/components/NarrationEntityCards.test.tsx` |
| T-2.3 | Pointer/focus movement from trigger into card | The card remains open while pointer or focus is within either; focus styling stays visible and the narration remains untrapped | `frontend/src/components/NarrationEntityCards.test.tsx` |
| T-2.4 | Escape, close button, outside pointer, and focus leaving | Escape/close dismiss and restore trigger focus; outside action and focus leaving dismiss without opening another UI; no stale card remains | `frontend/src/components/NarrationEntityCards.test.tsx` |
| T-2.5 | Browser viewport and motion checks | Card flips/clamps at viewport edges, does not obscure its trigger when space exists, and reduced motion retains static mark/card styling with no layout jump | `frontend/src/components/NarrationEntityCards.test.tsx` (plus manual browser check) |

### WP-3: Preserve World Builder selection and manual-pinning conventions

| ID | Exercises | Expected observable outcome | Target file |
|---|---|---|---|
| T-3.1 | Hover/focus a card, then deliberately open it in World Builder | Inspection alone leaves `selectedEntityId` unchanged; “Open in World Builder” sets the existing selection/focus path once and opens the matching canon or pending entry | `frontend/src/components/NarrationEntityCards.test.tsx` |
| T-3.2 | Canon, pending, and rejected entities | Canon and pending narration marks can open labelled cards; rejected entities remain absent and cannot be activated from narration | `frontend/src/components/NarrationEntityCards.test.tsx` |
| T-3.3 | Native selection wholly on a marked phrase | No “Pin to world assets” action is created for that selection, the text remains selected, and no entity create is invoked | `frontend/src/components/NarrationEntityCards.test.tsx` (plus manual browser check) |
| T-3.4 | Native selection on unmarked narration, including ordinary double-click/drag | The existing pending manual-pin toolbar and create behavior remain available and unchanged | `frontend/src/components/NarrationEntityCards.test.tsx` (plus manual browser check) |
| T-3.5 | Source/network regression | Card use adds no entity GET, backend/OpenAPI/store/meta change, or alternate approval/pinning flow; App still passes the one loaded entity array | `tests/test_narration_entity_cards_frontend.py` |

## 3. Work Packages

### WP-1: Build the compact entity card and a dependency-free placement helper

- **Files:** `frontend/src/components/EntityCard.tsx` (new),
  `frontend/src/components/EntityCard.test.tsx` (new),
  `frontend/src/lib/entityCard.ts` (new).
- **Inputs:** `frontend/src/types.ts` already defines `WorldEntity` with `name`,
  `EntityKind`, `aliases`, `notes`, and `EntityStatus`. Existing visual tokens and
  compact panel/button treatment are in `frontend/src/index.css`; World Builder
  already uses human-readable kind labels. Tests use Vitest and do not require a
  browser component-testing framework.
- **Outputs:** a pure placement function in `entityCard.ts`; a presentational
  `EntityCard` React component in `EntityCard.tsx`; and tests T-1.1 through T-1.4
  written before the component. The component accepts the entity, stable label/id
  values, measured position, a close callback, and a deliberate World Builder
  callback. It renders no storage metadata and performs no I/O.
- **Acceptance criteria:** all own Test Spec cases pass. The card visibly presents
  name, kind, status, every alias, and full notes, with explicit empty fallbacks.
  Its labelled `region` is non-modal, has a keyboard-usable close button, and adds
  no focus trap. Placement honors an 8px viewport gutter, prefers above, flips
  below if required by measured card height, and clamps horizontally; the helper
  has no DOM, React, or runtime positioning dependency. The card's files contain
  no fetch, API import, store, logger, or entity name output to `console`.
- **Patterns used/created:** apply accepted
  [PAT-ARCH-014](../patterns/architecture/PAT-ARCH-014-client-derived-display-marks.md).
  No pattern is created; PAT-ARCH-019 remains proposed.

### WP-2: Wire one accessible card controller to narration entity marks

- **Files:** `frontend/package.json`, `frontend/package-lock.json`,
  `frontend/src/components/NarrativeLog.tsx`,
  `frontend/src/components/EntityCard.tsx`,
  `frontend/src/components/NarrationEntityCards.test.tsx` (new),
  `frontend/src/index.css`.
- **Inputs:** `segmentText` returns `{text, entity?: WorldEntity}` from the
  already-loaded `entities` prop, and excludes rejected entities. WP-1 exports
  `EntityCard` and a placement helper with the described inputs. `NarrativeLog`
  owns all visible marks for a log and already imports React DOM hooks; manual
  pinning and World Builder callbacks remain compatible with the current props.
  Add the smallest DOM-capable Vitest environment needed for behavior tests.
- **Outputs:** tests T-2.1 through T-2.5 first; one parent-owned active-mark state
  and overlay lifecycle in `NarrativeLog`; focusable mark triggers with linked
  card ids; card placement/dismissal wiring; compact `.entity-card` styles and a
  visible trigger focus state in `index.css`. No entity data is copied into a new
  store and no new provider is introduced.
- **Acceptance criteria:** all own Test Spec cases pass and `npm run build` exits
  0. Pointer hover and focus immediately reveal the matching loaded entity; tap
  or click toggles it and Enter/Space activates the same behavior. The log renders
  at most one non-modal card. The card stays open while pointer or focus is inside
  either trigger or card; Escape and close dismiss and return focus to the exact
  trigger, while outside pointer and focus leaving dismiss without stealing focus.
  Re-rendering due to unchanged messages/entities MUST NOT add, refetch, or replay
  a second active card. Reject rows never become triggers because the existing
  matcher remains authoritative. Stored message content/meta and plain text
  rendering are unchanged; no overlay is rendered for edit boxes, admin/roll
  cards, or command echoes.
- **Patterns used/created:** apply accepted PAT-ARCH-014 and
  [PAT-ARCH-017](../patterns/architecture/PAT-ARCH-017-persistent-explorer-contextual-workspaces.md)
  for retaining the existing App/explorer ownership boundary. No pattern is
  created; PAT-ARCH-019 remains proposed.

### WP-3: Connect deliberate card navigation and protect the manual-pin boundary

- **Files:** `frontend/src/App.tsx`, `frontend/src/components/NarrativeLog.tsx`,
  `frontend/src/components/NarrationEntityCards.test.tsx`,
  `tests/test_narration_entity_cards_frontend.py` (new).
- **Inputs:** App already owns `entities`, `selectedEntityId`, `focusEntityId`, and
  `worldBuilderOpen`, and WorldBuilder already focuses a supplied entity in its
  correct canon/discoveries tab. `NarrativeLog` from WP-2 owns one active card and
  exposes a deliberate “Open in World Builder” callback. Existing
  `prepareManualWorldPin` and native `window.getSelection()` flow operate on each
  narration paragraph and may span React text/mark nodes.
- **Outputs:** tests T-3.1 through T-3.5 first; one App callback passed to
  `NarrativeLog` that updates existing selection/focus state and opens World
  Builder; one mark-selection guard in the manual-pin selection path; and focused
  Python source-contract regressions. No new entity endpoint, frontend store,
  entity-copy model, pin mutation, or approval UI is added.
- **Acceptance criteria:** all own Test Spec cases pass, as do the existing manual
  pin tests and `npm run build`. Hover, focus, card close, and outside dismissal
  never change `selectedEntityId` or open World Builder. The explicit card action
  selects only the matched loaded entity, requests the established focus path,
  and opens the existing modal, with pending entities entering Discoveries and
  canon entities entering Canon Lore. Rejected entities cannot reach this action
  from a narration mark. A range wholly selecting an existing entity-mark span
  is not represented as a manual pin and does not call the entity create
  operation; unmarked selections retain all current toolbar, status, retry, and
  pending creation behavior. Contract tests forbid backend changes and a second
  entity GET/store.
- **Patterns used/created:** apply accepted PAT-ARCH-014 and PAT-ARCH-017.
  No pattern is created; PAT-ARCH-019 remains proposed.

## 4. Other Details (at most ten lines)

- **Risks:** fixed geometry near scroll containers and focus/hover handoff are
  browser-sensitive; measured placement plus DOM interaction tests and the manual
  checklist cover the accepted boundary cases.
- **Rollback plan:** revert the frontend-only component, tests, wiring, and styles;
  no data, schema, migration, or approval-state rollback is needed.
- **Patterns applied/created:** PAT-ARCH-014 and PAT-ARCH-017 applied as accepted;
  none created or modified, and ADR-0029/PAT-ARCH-019 remain proposed.
- **Non-goals:** backend/API/schema work, a new entity cache/fetch/store, general
  tooltip infrastructure, modal behavior, evidence display, entity approval or
  editing in the card, and pinning an already-highlighted name.
