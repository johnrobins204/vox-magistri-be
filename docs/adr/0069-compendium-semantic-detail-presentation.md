---
id: ADR-0069
status: accepted
date: 2026-12-17
requirement: REQ-0100
supersedes: null
superseded_by: null
---

# Present complete compendium details through domain-specific semantic sections

## Context

[REQ-0100](../requirements/LOG.md#req-0100) expands the implemented
[SPEC-0086](../specs/SPEC-0086-compendium-grouped-navigator.md) detail frame
without changing its six domains, tabs, navigator/filter behavior or modal
route. The current `ReferenceEntryCard` is one normalized list: species shows
description and traits; classes show a subset of facts and features; weapons
show core combat fields and property names/details; rules show description;
creatures show only CR, AC, HP and alignment; backgrounds show description and
benefits. The backend models and committed JSONL retain materially more data.
The frontend therefore has a real presentation decision, with multiple viable
ways to own and test field-specific rendering. This fires the ADR trigger for
two or more genuinely viable approaches.

## Findings

| Fact | Evidence | Consequence |
|---|---|---|
| The six-domain registry and no-route modal are established frontend behavior | `frontend/src/features/compendium-browser/domainRegistry.ts`; `Compendium.tsx`; ADR-0065/0066/0067 | Preserve them; this is a detail-rendering change, not a new navigation or data surface |
| The navigator state and selection frame are implemented | `Compendium.tsx`; `components/CompendiumDetail.tsx`; SPEC-0086 | Reuse selection and accessibility lifecycle |
| Backend species omits no residual keys and exposes typed promoted fields plus residual | `app/reference/species.py`; `app/reference/species.jsonl` | Species details need promoted implications and selected residual trait/subspecies facts |
| Class records retain description, casting, hit die, abilities, saves, features and residual | `app/reference/classes.py`; `classes.jsonl` | Render class mechanics and ordered level features, not a summary-only subset |
| Weapon records retain base properties and richer residual property type/description/detail | `app/reference/weapons.py`; `weapons.jsonl` | Property meaning and versatile details are present but currently reduced to a name/detail string |
| Rules retain rich Markdown descriptions and typed provenance; residual is ordering/context metadata | `app/reference/rules.py`; `rules.jsonl` | Preserve semantic prose/tables and do not render an unlabelled residual object |
| Creature records retain a complete promoted stat block: defenses, speed, abilities, saves, skills, senses, languages, XP and every action category | `app/reference/creatures.py`; `creatures.jsonl` | Current five-fact creature card is the largest confirmed omission and all retained sections require review |
| Creature residual additionally retains typed attack detail, initiative, modifiers, ranges and category/environment facts | `app/reference/creatures.jsonl` | Select documented useful residual fields only; do not iterate arbitrary residual keys |
| Backgrounds retain all benefit types and descriptions; residual duplicates them with cross-references | `app/reference/backgrounds.py`; `backgrounds.jsonl` | Verify every benefit category rather than inventing extra background content |
| Frontend detail presentation is already feature-private | `components/ReferenceEntryCard.tsx`; PAT-ARCH-032 | Private React components may change without barrel expansion |
| Existing module styles include stat, fact, prose, pill and table roles not fully used by the current card | `frontend/src/styles/modules/Compendium.module.css` | CSS needs only readability/layout hooks proven by React output; no new semantic-token layer |

## Decision Drivers

Scores are 1 (poor) to 5 (strong), multiplied by weight; maximum 120.

| Dimension | Weight | Why it matters here |
|---|---:|---|
| Simplicity / smallest-edit fit | 3 | Solo, part-time work should extend the existing card |
| Reversibility | 3 | A pre-launch presentation contract should remain easy to reshape |
| Maintainability | 3 | Six domains and long stat blocks must remain comprehensible |
| Reuse of existing patterns/dependencies | 2 | PAT-ARCH-031/032 and existing React/Vitest/CSS stack suffice |
| Fun / learning value | 2 | Constraint 5 makes this legitimate but not dominant |
| Performance / scalability | 1 | Rendering one selected entry at a time bounds the work |
| Security hardening | 1 | Read-only local catalog data; no new boundary is requested |
| Complete semantic readability | 4 | Every visible domain, especially creatures, must be audited |
| Typed residual fidelity | 3 | Valuable residual fields must not be dumped or silently lost |
| React/CSS ownership clarity | 2 | Structure belongs to React; visual readability belongs to CSS |

## Considered Options

1. **Domain-specific private React detail presenters.** Keep the card shell and
   domain switch, give each domain a small typed presenter, and use explicit
   semantic sections for prose, definition lists, stats, lists and action blocks.
   Add narrow TypeScript residual shapes for only adopted fields.
2. **One generic detail schema plus one universal renderer.** Convert every
   domain into a common section/row/metric/pill data model and render that schema
   uniformly.
3. **Status quo, with localized additions.** Continue the current universal
   `StandardizedCardContent` rows and add missing creature/species/etc. rows.

## Rubric Scoring

| Dimension | Option 1 | Option 2 | Option 3 |
|---|---|---|---|
| Simplicity | 4: one existing feature, private presenters | 2: adds a second presentation schema and adapter layer | 5: no new shape |
| Reversibility | 5: each domain remains independently editable | 4: schema can evolve, but every adapter depends on it | 5: smallest initial surface |
| Maintainability | 5: field meaning lives beside its domain | 3: universal schema hides domain-specific exceptions | 2: one growing switch already omits many fields |
| Reuse | 5: reuses shell, frame, rich text and module | 4: reuses those plus a new abstraction with one call site | 5: reuses current normalization |
| Fun | 4: meaningful semantic stat-block design | 3: schema machinery dominates | 1: mostly extending lists |
| Performance | 5: only selected entry renders | 4: additional projection is still bounded | 5: same selected-entry bound |
| Security | 5: no boundary or dependency | 5: no boundary or dependency | 5: no boundary or dependency |
| Complete semantics | 5: sections can match each domain's facts | 4: common primitives cover most, but creature ordering/actions need exceptions | 1: flat rows fail long and grouped content |
| Typed residual | 5: explicit allowlist per domain | 4: residual values must be flattened before semantic checks | 1: current `Record` access encourages selective gaps |
| Ownership clarity | 5: React structure and CSS hooks stay distinct | 4: generic model obscures responsibility but remains split | 4: current split is clear, yet additions are not semantic |
| **Weighted total** | **115** | **86** | **73** |

## Decision Outcome

Choose **option 1 (115/120)**. Keep `ReferenceEntryCard` as the feature-private
shell and replace broad normalized rows with explicit typed presenters for the
six domains. Reuse shared rich-text rendering, but add only small private shared
primitives when two concrete domains need the same structure. Domain presenters
MUST include all relevant promoted fields and a reviewed allowlist of valuable
typed residual fields; they MUST NOT iterate or serialize `residual` wholesale.
Species, class, weapon, rule and background omissions are audited alongside
creatures rather than fixing creatures alone. The complete result still renders
through the existing detail frame and six lazy domain loaders.

Trade-off: some presentation definitions repeat across domains, but that is
preferred to inventing a second schema abstraction with one consumer.

## Consequences

- Positive: semantic headings, definition lists, stat grids, property/action
  sections and tables match the actual data; the creature stat block becomes
  complete; residual use becomes reviewable.
- Negative: `ReferenceEntryCard` gains more private TSX and tests; CSS audit
  hooks may need expansion for readable long content.
- Packaging: React owns structure, TypeScript residual projections and Vitest
  behavior/structural tests. CSS owns only required detail layout, wrapping,
  tables, stat/action rhythm and responsive readability. Python governance
  and docs remain separate test-first packages.
- No backend/model/ingestion work, dependency, route, dataset/domain addition,
  navigator behavior change or accepted-pattern semantic change is proposed.
- Implementation remains blocked until the human accepts this proposed ADR.

## Pattern Impact

- PAT-ARCH-032 is preserved: all presenters stay private to the Compendium
  feature and the public barrel does not expand.
- PAT-ARCH-031 is preserved: `Compendium.module.css` remains the module owner;
  only CSS required for readable detail layout may change.
- No new pattern is needed: domain-private presentation has only this concrete
  use site, so a reusable architectural pattern would be speculative.
