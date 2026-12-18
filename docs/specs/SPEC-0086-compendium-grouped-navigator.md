---
id: SPEC-0086
requirement: REQ-0097
adr: ADR-0067
status: implemented
date: 2026-12-17
---

# Grouped compendium navigator with adjacent detail frame

## 1. Requirement

[REQ-0097](../requirements/LOG.md#req-0097); accepted [ADR-0067](../adr/0067-compendium-grouped-navigator-detail-frame.md), option A. This spec records that acceptance and does not edit the ADR.

- **Gate G1 satisfied (2026-12-17):** the human explicitly accepted ADR-0067 as the single gate; its canonical record confirms acceptance and no additional gate. This also permits only the documentation-only PAT-ARCH-031 INDEX status sync. No package edits the ADR, changes accepted pattern semantics, creates or accepts a pattern, or adds a semantic token.
- Design: grouped disclosure navigator (nested lists, not `role="tree"`), named detail frame, container-query drill-in; existing registry, `ReferenceEntryCard`, species helpers and dataset fields only. Backend API, route, model or dataset-shape change: **none**; no `app/` file.
- Preserve PAT-ARCH-032 (barrel unchanged; `Compendium.tsx` sole module importer) and PAT-ARCH-031 (four-layer order, leftward only, one global import owner, module-owner import).
- **Scope:** frontend-only. No backend endpoint, route, service, model, API contract, wire shape or dataset shape is added or changed.

## 2. Test Spec

Test-first: write the package's tests, run them, retain the stated red, then edit production files. Frontend commands run in `frontend/`: `npx vitest run <file>`, `npm run test`, `npm run build`. Python: `scripts/gate.sh <test file>`; after WP-5 also `scripts/gate.sh` and `scripts/quick-regression.sh --frontend`. **Gate G1 is satisfied on 2026-12-17:** ADR-0067 is canonically `accepted`; there is no additional gate and implementation remains pending.

Accessibility evidence is the normative [WAI-ARIA APG Tree View](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/) contract (which would require complete keyboard behaviour), [APG Disclosure Navigation](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation/) (native buttons plus `aria-expanded`), and WCAG 2.2 [Reflow](https://www.w3.org/TR/WCAG22/#reflow), [Use of Color](https://www.w3.org/TR/WCAG22/#use-of-color), [Focus Visible](https://www.w3.org/TR/WCAG22/#focus-visible), [Target Size (Minimum)](https://www.w3.org/TR/WCAG22/#target-size-minimum), and [Status Messages](https://www.w3.org/TR/WCAG22/#status-messages).

**Shared contract** (`F` = `frontend/src/features/compendium-browser/`; registry, loaders, name/id filtering, `F/index.ts` exports and `ReferenceEntryCard` facts stay; the tile grid `compendiumResults` goes):
- Navigator: `<nav aria-label="{Label} entries">` of nested lists. Group = `<li>` with `<button type="button" aria-expanded>` (label, count) and a `<ul id>` (`aria-controls`) rendered only while expanded; a `label: null` group lists entries without a toggle. Entry = `<li><button type="button" data-entry-id>` (name, summary), `aria-current="true"` when selected. No `role="tree"`/`treeitem`.
- Detail: `<section aria-label="Entry detail">`: `Select an entry to see its details.` until selection, then a `Back to {label} list` button and `ReferenceEntryCard` (heading `tabIndex=-1`). A domain change clears selection.
- Status: when loaded, one `role="status"`: `Showing {n} of {total} {label}.` (non-empty query, matches), `No {label} match.`, `No {label} available.` (empty catalog), else empty; `{label}` is the lower-case domain label.
- Panes: layout `<div data-pane="list|detail">`. After selecting, focus moves to the detail heading only if the navigator is not rendered (`navEl.getClientRects().length === 0`); Back focuses the originating entry. The root drops `reference-browser` (its global `> div` rule would restyle the layout `div`).
- Class hooks: keep the existing `compendium*` hooks except `compendiumResults`; add `compendiumStatus compendiumLayout compendiumNavigator compendiumGroup compendiumGroupToggle compendiumEntryList compendiumEntry compendiumEntrySummary compendiumDetail compendiumDetailPlaceholder compendiumDetailBack`. Only `Compendium.tsx` imports the module; it passes `styles` to private children as `classes`, used as `className={classes.hook}`.
- **Manual evidence** (jsdom has no container queries): the CSS Developer runs `npm run dev` in `frontend/`, reports each item performed or not; WP-5 copies it. M1 root at least 40rem wide: side-by-side, else one pane plus Back. M2 320px and 400% zoom: no horizontal scroll. M3 keyboard only: every control operable, focus visible; narrow select focuses the detail heading, Back returns to the entry; wide select keeps focus. M4 screen reader (if any): expanded state, current entry, status announced. M5 reduced motion; 656 creatures scroll in the navigator, groups collapsed.

### WP-1

| ID | What is exercised | Expected observable outcome | Target file |
|---|---|---|---|
| REQ97-GATE-01 | ADR-0067 and neighbours | ADR-0067 `accepted` with the 2026-12-17 acceptance record, `requirement: REQ-0097`, and no additional gate; ADR-0066 and PAT-ARCH-032 `accepted`; no `PAT-ARCH-033` in INDEX or on disk | `tests/architecture/test_req0097_compendium_navigator_governance.py` |
| REQ97-GOV-01 | Ownership | Five packages; writers Python Developer (governance/lint), React, React, CSS, Documentation/Tooling Writer (workflow/docs, docs-only, no Python or product edit); each test-first with Gate G1; no second gate | same file |
| REQ97-GOV-02 | Scope | No Files list names `app/`; React/Python packages list no `.css`; CSS lists no `.ts`/`.tsx` except `*.test.ts`; spec says backend change **none** | same file |
| REQ97-GOV-03 | INDEX | PAT-ARCH-031 INDEX status equals its file's `accepted` status, with no semantic change | same file |
| REQ97-GOV-04 | Evidence | Spec ends with `## Verification evidence` naming WP-1..WP-5, red/green results and M1-M5; red until WP-5 | same file |

### WP-2

| ID | What is exercised | Expected observable outcome | Target file |
|---|---|---|---|
| NAVMODEL-01 | Invariants, all domains | Each input entry is in exactly one group; input not mutated; empty input gives `[]` | `frontend/src/features/compendium-browser/navigatorModel.test.ts` |
| NAVMODEL-02 | Species | Groups 5.5e, 5e, Third-party, then `Other` (null edition) | same file |
| NAVMODEL-03 | Classes | One group per root, root first then subclasses by name; label via `all` when the root is filtered out; orphan subclass is a root | same file |
| NAVMODEL-04 | Weapons, creatures | Groups by normalised `damage_type`/`type`, blank last as `Other`; summaries `1d8, Slashing`, `CR 0.25, Small` | same file |
| NAVMODEL-05 | Rules, backgrounds | Rules by edition bucket while each has 40 or fewer entries, else by initial (`#` non-letters); backgrounds one `label: null` group; summaries for all six domains per WP-2 | same file |

### WP-3

| ID | What is exercised | Expected observable outcome | Target file |
|---|---|---|---|
| NAV-SEM-01 | Semantics | `nav` named `{Label} entries`; groups `aria-expanded="false"` with counts, no entry buttons; no `tree`/`treeitem`; expand lists entries, collapse removes them | `frontend/src/features/compendium-browser/Compendium.test.tsx` |
| NAV-SEL-01 | Selection | Placeholder first; clicking an entry sets `aria-current="true"` on it alone and `Entry detail` shows its facts | same file |
| NAV-SRCH-01 | Search | A query expands matching groups, omits empty ones, status `Showing n of total ...`; no-match and empty texts per contract; clearing collapses all but the selected entry's group | same file |
| NAV-DOM-01 | Existing behavior | Registry, lazy loader, loading, retry and stale-request tests pass (revised to expand and select); a domain change clears selection, expansion, detail | same file |
| NAV-PANE-01 | Pane flow | `getClientRects` stubbed empty: selecting focuses the detail heading with `data-pane="detail"`, Back gives `list` and refocuses that entry; stubbed non-empty: selecting leaves focus on the entry | same file |
| NAV-STRUCT-01 | Structure | Root lacks `reference-browser`; `index.ts` exports equal today's asserted list; new components unexported; no neighbour imports internals; one `.module.css` import, in `Compendium.tsx` | `frontend/src/features/compendium-browser/compendium.structure.test.ts` |

### WP-4

| ID | What is exercised | Expected observable outcome | Target file |
|---|---|---|---|
| CSS-NAV-01 | Ownership, layers | One `@layer modules` block; no `@import`, `--primitive-*`, custom-property declaration or `.reference-browser` selector | `frontend/src/styles/compendium.css.test.ts` |
| CSS-NAV-02 | Hook contract | Each contract hook is defined in the module and applied in `Compendium.tsx`, `components/CompendiumNavigator.tsx` or `components/CompendiumDetail.tsx`; tile `compendiumResults` rules gone | same file |
| CSS-NAV-03 | Responsive | `.compendium` has `container-type: inline-size`, a name and a `max-height` reset; `@container` at `min-width: 40rem` gives two columns; a narrow `@container` (`max-width: 39.99rem`) inside `@supports (container-type: inline-size)` hides the other pane per `data-pane` and shows Back (hidden elsewhere); `min-width: 0`, `overflow-wrap: anywhere` | same file |
| CSS-NAV-04 | States | Selected `[aria-current="true"]` has `border-inline-start` and `font-weight` cues; `[aria-expanded]` chevron; `:focus-visible` on toggle, entry, Back, search; `min-height` at least 1.5rem on those; transitions off under `prefers-reduced-motion` | same file |
| CSS-NAV-05 | Global owner | Layer, leftward-dependency, module-owner and one-global-import audits stay green, unedited | `frontend/src/styles/style-audit.test.ts` |

### WP-5

| ID | What is exercised | Expected observable outcome | Target file |
|---|---|---|---|
| REQ97-GOV-03 / 04 | INDEX consistency, evidence | GOV-03 remains green after the G1 metadata sync; GOV-04 is green only after evidence is recorded (tests live in the WP-1 file) | `tests/architecture/test_req0097_compendium_navigator_governance.py` |
| REQ97-DOC-01 | Final gates, manual evidence | Focused pytest, `scripts/gate.sh`, `scripts/quick-regression.sh --frontend`, `npm run test`, `npm run build` and M1-M5 recorded truthfully (performed or not); unrelated failures named | `docs/specs/SPEC-0086-compendium-grouped-navigator.md` |

## 3. Work Packages

### WP-1: Add governance tests for the single gate, scope and evidence
- **Code-writer:** Python Developer (governance/lint route)
- **Files:** `tests/architecture/test_req0097_compendium_navigator_governance.py` (new); nothing else.
- **Inputs:** Gate G1 is satisfied on 2026-12-17; read-only ADR-0067, ADR-0066, PAT-ARCH-031/032 files, `docs/patterns/INDEX.md`, this spec. Unique basename (`tests/architecture` has no `__init__.py`).
- **Outputs:** REQ97-GATE-01 and REQ97-GOV-01..04.
- **Acceptance criteria:** G1 is already satisfied; write the tests, run `scripts/gate.sh tests/architecture/test_req0097_compendium_navigator_governance.py`; expected red is only GOV-04, retained as evidence. Use `re` over named paths and headings; no git call, frontend import or LOG parsing; never write or infer acceptance. Ruff and Black clean. GATE-01 and GOV-01..03 pass now; GOV-04 passes after WP-5.
- **Patterns used/created:** PAT-ARCH-024 (accepted); none created.

### WP-2: Add the pure grouping and summary model
- **Code-writer:** React Developer
- **Files:** `frontend/src/features/compendium-browser/navigatorModel.ts` (new); `frontend/src/features/compendium-browser/navigatorModel.test.ts` (new); no other file.
- **Inputs:** Gate G1 satisfied. `CompendiumDomain`/`CompendiumEntry` (`types.ts`), `getSpeciesGroupKey` and `SPECIES_GROUPS` (`compendiumBrowserLogic.ts`), wire shapes in `frontend/src/types.ts`.
- **Outputs:** `buildNavigatorGroups(domain, visible, all = visible): NavigatorGroup[]`, `summarizeEntry(domain, entry, all = [])`, type `NavigatorGroup {key: string; label: string | null; items: CompendiumEntry[]}`, `RULES_BUCKET_MAX = 40`; none exported from the barrel.
- **Acceptance criteria:** G1 is satisfied. Add NAVMODEL-01..05, run `npx vitest run src/features/compendium-browser/navigatorModel.test.ts`, retain the red (module missing); no production edit before it. Then pure functions, no I/O or mutation, items sorted by name (`localeCompare`). Species use `getSpeciesGroupKey` in `SPECIES_GROUPS` order, null edition last as `Other`. Classes: one group per root (`parent_id` null or absent from `all`), label from `all`, root first. Weapons by `damage_type`, creatures by `type` (trimmed lower-case key, capitalised label, blank = `Other` last). Rules by the same `edition`/`third_party` buckets, or by upper-case initial (`#` non-letters) when any bucket exceeds `RULES_BUCKET_MAX`. Backgrounds one `label: null` group. Summaries use structured fields only, never prose: species `creature_type`; class `Hit die: {value}` (the `hit_die` fact) else `Subclass of {root name}`; weapon `{damage_dice}, {damage_type}` skipping blanks; creature `CR {cr}, {size}`; rule `source`; background `Benefits: {n}` when `benefits` is non-empty. Report the rules count per edition bucket (read-only look at `app/reference/rules.json`). Pass NAVMODEL-01..05, `npm run test`, `npm run build`.
- **Patterns used/created:** PAT-ARCH-032 (accepted); none created.

### WP-3: Build the navigator, detail frame and pane behavior
- **Code-writer:** React Developer
- **Files** (under `frontend/src/features/compendium-browser/`): `Compendium.tsx`; `components/CompendiumNavigator.tsx` (new); `components/CompendiumDetail.tsx` (new); `components/ReferenceEntryCard.tsx`; `types.ts`; `useCompendiumBrowser.ts`; `Compendium.test.tsx`; `compendium.structure.test.ts`. No CSS, `index.ts`, registry, API or Python file.
- **Inputs:** Gate G1 satisfied; WP-2 merged. `Compendium.tsx` renders a tile grid from `useCompendiumBrowser(domain)` (`entries` filtered, `total`, `query`, `loading`, `error`, `reload`, `setQuery`).
- **Outputs:** Private Navigator and Detail components; state `selectedId`, `pane`, `expanded: Set<string>`; additive `all` (unfiltered catalog) on the hook result; optional `headingRef` on `ReferenceEntryCard`; every contract hook applied as `classes.*`; revised and new tests.
- **Acceptance criteria:** G1 is satisfied. Revise and add NAV-SEM-01..NAV-STRUCT-01, run `npx vitest run src/features/compendium-browser`, retain the red; tile-era tests (a heading right after load) now expand the group and click the entry; no production edit before the red. Then: `buildNavigatorGroups(domain, browser.entries, browser.all)`; a query change sets `expanded` to every group key in the result (empty query: only the selected entry's group); a group button toggles its key; a domain change resets selection, `expanded`, `pane`. Selecting sets `selectedId`, `pane="detail"` and, if the navigator's `getClientRects().length` is 0, focuses the detail heading after commit. Back sets `list` and focuses the button whose `dataset.entryId` equals the selected id (compare in JS). No `role="tree"`, dependency, new `index.ts` export, CSS or backend change. Pass NAV tests, `npm run test`, `npm run build`.
- **Patterns used/created:** PAT-ARCH-032 (accepted); none created.

### WP-4: Style the navigator, detail frame and responsive panes
- **Code-writer:** CSS Developer
- **Files:** `frontend/src/styles/modules/Compendium.module.css`; `frontend/src/styles/compendium.css.test.ts`. Verify only, do not edit: `frontend/src/styles/style-audit.test.ts`, `frontend/src/index.css`, `frontend/src/styles/components/ReferenceBrowser.css` and every TSX file.
- **Inputs:** Gate G1 satisfied; WP-3 merged with every contract hook in TSX. Existing semantic roles suffice; literal rem sizes already occur in the module. Legacy `.campaign-workspace` (components layer) sets `max-height: 55%` and `display: grid`.
- **Outputs:** Updated module and CSS tests; manual evidence M1-M5 reported.
- **Acceptance criteria:** G1 is satisfied. Rewrite CSS-NAV-01..04, run `npx vitest run src/styles/compendium.css.test.ts`, retain the red; then edit only the module so every CSS-NAV row holds. Drop the tile rules; `.compendiumDetail article` keeps the old tile look. Default layout is stacked, both panes visible, Back hidden (usable without container-query support). `.compendium` is the container (`container: compendium / inline-size`). At `@container compendium (min-width: 40rem)`: columns `minmax(14rem, 18rem) minmax(0, 1fr)`, navigator scrolling internally; below it, inside `@supports (container-type: inline-size)`, one pane per `data-pane`. `primitives -> semantics -> components -> modules`: semantic roles only, no new custom property or global import. Edit no TSX; report a missing hook to the React Developer. Run M1-M5 and report each. Pass CSS-NAV-01..05, `npm run test`, `npm run build`.
- **Patterns used/created:** PAT-ARCH-031 (preservation constraint; INDEX status synced via G1), PAT-ARCH-032 (accepted); none created.

### WP-5: Record evidence and verify canonical status
- **Code-writer:** Documentation/Tooling Writer (workflow/docs route; documentation-only, not the Python Developer)
- **Files:** `docs/specs/SPEC-0086-compendium-grouped-navigator.md`; verify only `docs/patterns/INDEX.md` (PAT-ARCH-031 status cell). No ADR, pattern file, LOG, backend, frontend, CSS, Python or test file; no product behavior.
- **Inputs:** G1 is satisfied and the PAT-ARCH-031 INDEX metadata was synchronized without semantic change. WP-1..WP-4 complete with retained red/green output and the WP-4 M1-M5 report. WP-1's REQ97-GOV-04 is red.
- **Outputs:** `## Verification evidence` appended after Section 4 (outside package slices); spec `status: implemented`; no accepted-pattern semantic change.
- **Acceptance criteria:** Record evidence only after implementation packages pass. Run the focused governance pytest; expect only GOV-04 red. Then record per package: owner, commands, actual red and green results; M1-M5 verbatim (`not performed` when so); one bullet each, evidence under 1,500 bytes. Verify the PAT-ARCH-031 INDEX status matches its file; do not edit the index in WP-5. Run focused pytest, `scripts/gate.sh`, `scripts/quick-regression.sh --frontend`, `npm run test`, `npm run build`; name unrelated failures, never claim an unrun command. No LOG/backlog edit (Spec-column linkage is a backlog action), no commit. Pass GOV-01..04 and DOC-01. Until this package executes, `status` stays `accepted` and implementation stays pending.
- **Patterns used/created:** PAT-ARCH-024 (accepted), PAT-ARCH-031 (verification only); none created.

## 4. Other Details (at most ten lines)
- **Risks:** jsdom has no container queries, so CSS tests are source audits and M1-M5 carry layout evidence; rules bucket size is unmeasured, so a runtime 40-entry threshold covers both outcomes.
- **Rollback plan:** revert WP-5 through WP-1 in reverse order; frontend and docs only.
- **Patterns applied/created:** PAT-ARCH-032, PAT-ARCH-024 accepted; PAT-ARCH-031 accepted in its file, INDEX synced at G1; none created.
- **Non-goals:** backend, API or dataset-shape work; dependencies; semantic tokens; `role="tree"`; Campaign Explorer remediation; removing `ReferenceBrowser`/`SpeciesBrowser`/`SpeciesCard`; LOG edits; commits.

## Verification evidence
- WP-1/Python: red 4/1; green 5 pass.
- WP-2/React: missing-model red; green focused 5, frontend 218, build, quick 23+49.
- WP-3/React: red 15/10; green focused 25, frontend 224, build, quick regression.
- WP-4/CSS: red 3/1; green focused 4, CSS/audit 9, frontend 225, build, quick 23+49.
- WP-5/docs: governance 5 pass; quick 23+49; frontend 226/build pass. Full gate: 13 fail/2255 pass/4 skip; 12 unrelated, REQ-0097 budget failure corrected.
- M1 — not performed (no browser); M2 — not performed (no browser).
- M3 — not performed; M4 — no screen reader; M5 — not performed. Dev server HTTP 200.
