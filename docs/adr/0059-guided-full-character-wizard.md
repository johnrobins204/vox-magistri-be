---
id: ADR-0059
status: accepted
date: 2026-12-13
requirement: REQ-0087
supersedes: null
superseded_by: null
---

# Use a schema-complete guided character-sheet wizard with catalog-truthful tiles

## Context

ADR-0058 settled the canonical nested `CharacterResp`, not the editing UX.
`CharacterCreator.tsx` exposes only name, species, primary class/level, HP, AC,
abilities and conditions, while `app/models/character/character.py` and its
nested models expose story, proficiencies, progression, inventory, assets,
spellcasting, economy and metadata. Sheet order and full-field coverage remain
undecided.

Only `/reference/species` supplies an explicit creation consequence; `/weapons`
has factual stats, and rules/creatures are the remaining reference routes. No
catalog models lineages, classes/subclasses, backgrounds, alignments, feats,
items, spells, proficiencies or assets. A frontend-only design cannot hide those
gaps with invented descriptions.

Applicable patterns: accepted PAT-ARCH-005, PAT-ARCH-006 and PAT-ARCH-030,
plus proposed PAT-ARCH-026.

## Decision Drivers

| Dimension | Weight | Why it matters |
|---|---:|---|
| S: simplicity / smallest edit | 3 | The working modal should avoid framework churn. |
| R: reversibility | 3 | Frontend-owned steps must be cheap to reshape. |
| M: maintainability | 3 | The canonical model is deeply nested and the creator already dense. |
| U: existing code/dependencies | 2 | React 18, Vitest and current modal/species/CSS files suffice. |
| F: fun / learning | 2 | A useful sheet-like creator has hobby value. |
| P: performance/scalability | 1 | One character and small lists need no infrastructure. |
| X: security beyond defaults | 1 | No new route or trust boundary. |
| C: canonical coverage | 3 | Every `CharacterResp` path, including list items and metadata, must be reachable. |
| D: D&D sheet-order fit | 3 | Guided order is a hard requirement, not cosmetic polish. |
| T: truthfulness / scope | 3 | Consequences require existing data; gaps become backend dependencies. |
| V: test-first verifiability | 2 | Navigation, keyboard flow and no-loss round trips need Vitest evidence. |

## Considered Options

1. **Coordinated wizard modules:** one controller owns a cloned canonical draft;
   explicit step components edit it; one typed tile renderer receives only real
   catalog facts.
2. **Monolithic guided modal:** put every step and tile state in
   `CharacterCreator.tsx`.
3. **Generic schema/form engine:** infer controls and order from metadata with a
   universal renderer.
4. **Status quo:** retain the partial single-scroll form, species browser and
   class datalist.

## Rubric Scoring

Scores are 1 (poor)–5 (strong); maximum 130. Each cell cites a repository fact.

| Option | S | R | M | U | F | P | X | C | D | T | V | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---:|
| 1. Coordinated modules | 3—new steps, no package | 4—controller/steps/CSS are separable | 5—bounded owners replace one long file | 5—uses React/Vitest/current APIs | 4—new UX, no framework | 4—one draft/current catalogs | 4—same local/API boundaries | 5—matrix covers `CharacterResp` | 5—explicit sheet order | 5—adapter cannot invent facts | 5—focused Vitest units | **117** |
| 2. Monolithic modal | 4—few files | 3—editable but tightly coupled | 2—long creator grows further | 4—reuses every dependency | 3—UI work | 5—no new layer | 4—same boundaries | 4—possible but one owner | 4—order can be local | 4—truthful but hardcoding is easier | 2—large state setup | **90** |
| 3. Schema engine | 2—metadata/dispatch contracts | 4—metadata can change | 3—generic plus exceptions | 3—new abstraction | 5—learning-rich | 3—runtime interpretation | 4—same boundary | 5—traversal exposes all paths | 3—bespoke order metadata | 4—typed but complex | 4—table tests, less readable | **94** |
| 4. Status quo | 5—no edit | 5—nothing changes | 2—partial drift point | 5—current files | 2—no guided design | 5—current behavior | 4—current boundaries | 1—most paths absent | 1—not a wizard | 2—only species has implications | 2—partial-form tests | **75** |

## Decision Outcome

Choose **Option 1 (117/130)**. Keep one cloned canonical draft in a wizard
controller. Explicit steps cover identity/origin; class/progression;
abilities/proficiencies; combat/resources; equipment/treasure; spellcasting;
story; assets; then Record/technical fields. The spec must carry the exact
field-to-step matrix.

The controller owns Previous/Next, validation and final save. Step state stays in
the draft, and a completion test compares every serialized path after an edit
round trip. `id`, `ruleset`, `updated_at` and other wire fields go to Record
rather than being excluded.

Use a `ConsequenceTile` only when a typed adapter can provide id, label, summary,
selection and backend facts. Species supplies `character_creation_implications`;
weapons supply damage/range/property facts. Missing catalogs get truthful
unavailable/empty states while the raw field remains editable. Never turn
hardcoded suggestions, rules prose or generated text into a catalog. Dependencies
remain unchanged.

Recommended delivery split:

- **React package 1:** test the controller and all plain-field steps first
  (navigation, cancel, validation, preservation, roster integration).
- **React package 2:** add consequence-tile selectors and existing species/weapon
  adapters, including loading, empty, failure and unavailable-catalog states;
  no backend calls are added beyond existing GETs.
- **CSS package:** after behavior, style wizard chrome, responsive sheet grid and
  tiles in separate creator/tile CSS layers, not inside React packages.

## Consequences

- Positive: every field can be reached without rebuilding a partial character;
  the UI follows recognizable sheet sections and the modal/CSS stack remains
  current.
- Positive: ADR-0058 remains the canonical-shape decision; it is extended rather
  than replaced for this UX scope.
- Trade-off: more explicit files and a field-to-step matrix are required; a
  universal generated form would have a smaller conceptual edit but poorer UX.
- Test-first implications: assert ordered steps, focus/keyboard, retained edits,
  invalid-save blocking, one complete save, unchanged fields, factual tile,
  loading and missing-catalog states.
- Scope: all implementation remains frontend-only. Adding any catalog below
  requires a separately accepted backend requirement following PAT-ARCH-006.

## Missing catalog dependencies

1. Species lineage/subspecies relationships and consequences; entries are flat
   today.
2. Classes, subclasses and level/feature/hit-die consequences; labels are now
   hardcoded.
3. Backgrounds, alignment meanings, feats and feat consequences.
4. Skills, saving throws, tool/language/proficiency option catalogs and tier
   consequences.
5. Typed spell catalog with level, lists, preparation/slot consequences.
6. Armor, wondrous, consumable, general, quest-item and container catalogs;
   weapons lack complete inventory-item defaults.
7. Mount/vehicle and stronghold/facility/retainer catalogs with initial values
   and consequences.
8. Limited-use feature/resource catalogs and constraints for `economy_profile`.

## Pattern Impact

- Uses unchanged: accepted PAT-ARCH-005, PAT-ARCH-006; proposed PAT-ARCH-026.
- Adds accepted PAT-ARCH-030: schema-complete guided sheet editors with
  backend-truthful consequence tiles. No accepted pattern is changed.

