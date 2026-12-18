---
id: ADR-0067
status: accepted
date: 2026-12-17
requirement: REQ-0097
supersedes: null
superseded_by: null
---

# Present the compendium as a grouped disclosure navigator with an adjacent detail frame

## Context

[REQ-0097](../requirements/LOG.md#req-0097) replaces the tile grid in
`frontend/src/features/compendium-browser/`. Accepted
[ADR-0065](./0065-dedicated-frontend-compendium-composition.md),
[ADR-0066](./0066-compendium-application-menu-modal.md), PAT-ARCH-032 and
PAT-ARCH-031 fix the barrel, shell-modal host, six-domain lazy registry and CSS
ownership; all are preserved. None prescribes navigation semantics, grouping or
narrow-layout detail access, and several approaches are viable, so the
"two or more viable approaches" trigger in `docs/adr/README.md` fires.

## Findings

| Fact | Evidence | Consequence |
|---|---|---|
| One flat grid of `article` tiles per domain; no selection or detail state | `Compendium.tsx`, `components/ReferenceEntryCard.tsx` | Selection state, nav and detail frame are new; card facts are reusable |
| Six lazy full-list loaders; ids per file: species 68, classes 24, weapons 75, creatures 656, backgrounds 5 (rules not measured) | `domainRegistry.ts`, `app/reference/*.json` | Grouping must be client-derived; domains stay the lazy top level |
| Only native hierarchy is class -> subclass via `parent_id`; other grouping keys are edition/third_party, species `creature_type`, weapon `damage_type`, creature `type`/`size`/`cr` | `frontend/src/types.ts` (Species..Creature), `app/reference/*.py` | No dataset change needed; each domain picks one existing field |
| Species grouping helpers already exist | `compendiumBrowserLogic.ts` (`getSpeciesGroupKey`, `SPECIES_GROUPS`) | Reuse, do not rewrite |
| Campaign Explorer ships `role="tree"` and search-expands-groups but its tree has no arrow/Home/End handling (arrow keys appear only in the composer slash picker) | `CampaignExplorerSections.tsx`; grep for key handlers | Incomplete tree contract; not a model to copy |
| Modal `xl` is 880px, height min(85dvh,760px); width is set by the modal, not the viewport | `styles/base/modals.css`, `CompendiumModal.tsx` | Prefer a container query on the Compendium root |
| Global `.reference-browser > div` flex rule would style any new direct `div` child of the root, which still carries that class | `styles/components/ReferenceBrowser.css`, `Compendium.tsx` | CSS/React must avoid this cascade leak |
| Existing semantic roles (surface, border, accent wash, focus ring, gaps, strokes) already style the module; literal rem sizes already occur there | `semantic.css`, `Compendium.module.css` | Zero new semantic tokens required |
| Barrel test pins the exact export list | `compendium.structure.test.ts` | New internals stay private |

External evidence (cited from standards and guidance; no web tool was available
this session, so the spec author MUST verify the links before acceptance):
WAI-ARIA APG Tree View (role tree obliges roving tabindex, arrows, Home/End,
type-ahead) versus APG Disclosure Navigation (button + `aria-expanded`); APG
"no ARIA is better than bad ARIA"; WCAG 2.2 SC 1.4.10 Reflow, 1.4.1 Use of
Color, 2.4.7 Focus Visible, 2.5.8 Target Size (Minimum), 4.1.3 Status
Messages; NN/g and Material 3 list-detail guidance (side-by-side when wide,
one pane with an explicit back when compact).

## Decision Drivers

Scores 1-5; total = sum(score x weight) / 5.

| Dimension | Weight | Why |
|---|---:|---|
| Simplicity / smallest edit | 20 | Solo, part-time; extend the existing feature |
| Reversibility | 10 | Frontend-only, pre-launch |
| Maintainability | 15 | One person must own any custom keyboard logic |
| Reuse of patterns/components/data | 10 | REQ-0097 requires reuse |
| Fun / learning | 5 | Constraint 5 |
| Performance | 5 | Low; 656 creatures is the largest list |
| Security | 5 | Unchanged read-only GETs |
| Accessibility and keyboard correctness | 15 | Added: requirement demands evidence-based accessibility |
| Requirement fit (grouping, summary, detail frame, responsive) | 15 | Added: the stated MUSTs |

## Considered Options

- **A.** Grouped disclosure navigator (nested lists, group buttons with
  `aria-expanded`, selected entry `aria-current`) beside a detail frame;
  container-query responsive drill-in.
- **B.** APG `role="tree"` treeview with full keyboard model and detail frame.
- **C.** Flat filterable list with static group headings, no collapse, plus frame.
- **D.** Status quo tiles.

## Rubric Scoring

| Dimension | A | B | C | D |
|---|---|---|---|---|
| Simplicity | 4 - pure group fns, native buttons | 2 - roving focus and key handlers; no tree key code exists in repo | 4 - no expand state | 5 - no edit |
| Reversibility | 5 - feature-private | 4 - focus manager to unpick | 5 - feature-private | 5 - nothing to undo |
| Maintainability | 4 - small per-domain group/summary fns | 2 - custom keyboard contract to maintain | 4 - simple | 3 - flat grid of 656 tiles |
| Reuse | 5 - registry, card facts, species helpers, Explorer expand-set precedent | 3 - Explorer roles only, no key code | 4 - registry and card | 5 - unchanged |
| Fun | 4 - grouping and responsive layout | 5 - APG exercise | 2 - little new | 1 - none |
| Performance | 4 - groups collapsed by default | 4 - same collapse | 2 - 656 rows always rendered | 2 - 656 tiles rendered |
| Security | 5 - no boundary change | 5 | 5 | 5 |
| Accessibility | 5 - native semantics, no custom contract | 3 - correct only if fully built; Explorer already shows the half-built risk | 4 - headings, but long flat nav | 2 - 656 identical headings, no groups |
| Fit | 5 - tree-like groups, summaries, frame, drill-in | 5 - literal sketch | 3 - grouped, not a tree | 1 - violates the MUST |
| **Total** | **91** | **66** | **76** | **66** |

## Decision Outcome

Choose **A (91/100)**; D fails the requirement outright. Proposed design, all
frontend-only:

1. Keep the six-domain switcher and lazy registry. Add pure `groupBy` and
   `summarize` functions per domain from existing fields only: species by
   existing edition bucket; classes as parent with subclasses and hit-die
   summary; weapons by `damage_type`; creatures by `type`; rules by
   edition/source bucket, with an alphabetical-initial fallback if a measured
   count needs it; backgrounds (5) ungrouped. Summaries use structured fields,
   never invented or truncated prose.
2. Navigator is a labelled `nav` with nested lists; group headers are buttons
   with `aria-expanded`/`aria-controls` and a visible count. No `role="tree"`
   or `treeitem`. Search expands matching groups and announces the match count
   through a status region.
3. The detail frame is a named region that renders the existing facts from
   `ReferenceEntryCard`; before selection it shows an instruction; changing
   domain clears selection.
4. Wide container: navigator and frame side by side. Narrow container: one
   pane at a time, a Back button restores the list and returns focus to the
   originating entry, and focus moves to the detail heading only when the list
   is hidden. Fallback (stacked panes) is a spec-level choice, not a new ADR.
5. CSS: `Compendium.module.css` stays the sole module, owned by
   `Compendium.tsx`; no primitives, no `@import`, no global import, no new
   semantic token; selected state is not color-only; interactive targets meet
   a 24px minimum; reduced-motion respected. Resolve the global
   `.reference-browser > div` leak in the owning component, not the global file.
6. The barrel export list is unchanged; new components are private.

Traded away: literal APG tree traversal, and domains-as-tree-roots, which would
require eager multi-domain loading against ADR-0065.

## Consequences

- Positive: no dependency, backend, API, dataset or semantic-token change;
  native keyboard behaviour; existing six clients and wire types untouched.
- Negative: per-domain group/summary code; rules grouping needs a measured
  choice; Campaign Explorer keeps its incomplete `role="tree"` (out of scope);
  `ReferenceBrowser`, `SpeciesBrowser`, `SpeciesCard` stay as unused barrel
  exports (non-goal).
- Backend: none. No endpoint, route, model or dataset-shape work is planned or
  required; no file under `app/` is touched.
- Verification limit: jsdom cannot evaluate container queries, so behaviour
  tests cover state and ARIA, CSS tests are source audits, and a manual
  narrow/wide check is recorded as evidence.
- Package routing (test-first, one writer each): Python governance (thin),
  React structural and behaviour, CSS, then workflow/docs evidence.
- Acceptance record (2026-12-17): the human explicitly accepted this ADR as
  the single architecture gate for REQ-0097, including the documentation-only
  PAT-ARCH-031 INDEX status synchronization. No additional gate is required.
  This acceptance does not mark implementation complete; implementation
  remains pending until the specified test-first packages execute.

## Pattern Impact

No pattern is created, changed or superseded. PAT-ARCH-032 and PAT-ARCH-031 are
preserved; PAT-ARCH-017 is untouched. Promote a pattern only when a second
call site (for example a Campaign Explorer remediation) exists. The human's
single gate explicitly covers only documentation-only consistency work because
`docs/patterns/INDEX.md` lists PAT-ARCH-031 as `proposed` while the pattern
file and ADR-0063 say `accepted`; that INDEX cell remains for WP-5 and does
not constitute an accepted-pattern semantic change.
