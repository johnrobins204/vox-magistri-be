---
id: ADR-0058
status: accepted
date: 2026-12-13
requirement: REQ-0086
supersedes: null
superseded_by: null
---

# Use the canonical nested Character shape throughout the frontend

## Context

REQ-0086 is frontend-only, but the current frontend has split character ownership:

| Finding | Evidence |
|---|---|
| The backend read and session/campaign request contracts both expose the full nested `Character`. | `app/schemas/character.py`, `app/schemas/v1.py`, `app/models/character/character.py` |
| `identity`, `progression`, `hit_points`, and `abilities` are canonical nested backend fields. | `identity.py`, `progression.py`, `hit_points.py`, `ability.py` |
| Complete list/read routes already exist, so no backend read endpoint is missing. | `app/api/v1/characters.py` |
| The creator and local roster still use a separate flat model with `name`, `lineage`, `charClass`, `level`, `hpCurrent`, `hpMax`, and `STR..CHA`. | `frontend/src/lib/character.ts`, `roster.ts`, `CharacterCreator.tsx` |
| Session creation converts that flat model into an obsolete flat JSON request. | `frontend/src/lib/api.ts::createSession`, `frontend/src/lib/character.ts::toCharacterIn` |
| The rail, combat tracker, new-campaign flow, and roster handlers consume the flat shape. | `CharacterPanel.tsx`, `CombatTracker.tsx`, `NewCampaignModal.tsx`, `App.tsx` |
| The read-only backend roster already consumes `CharacterResp`, while local storage and session callers do not. | `CharacterRosterModal.tsx`, `types.ts`, `App.tsx` |
| Species selection has an existing reference API and browser; class selection has an existing in-component suggestion list. No new class endpoint is required. | `getSpecies`, `SpeciesBrowser.tsx`, `CharacterCreator.tsx` |
| Character presentation already has established modal, roster, form, token, and responsive layers. | `index.css`, `modal.css`, `primitives.css`, `character-creator.css`, `roster.css`, `species-browser.css` |

This follows PAT-ARCH-005's explicit typed contract and applies the canonical-shape
direction of PAT-ARCH-026 without changing either pattern. The current frontend
mapping is not a reusable boundary: it carries a superseded domain shape across
storage, editor, display, combat, and request paths.

## Decision Drivers

| Dimension | Weight | Why it matters here |
|---|---:|---|
| Simplicity / smallest edit | 3 | One hobby developer must update the creator and its concrete callers, not create a framework. |
| Reversibility | 3 | The local shape and observable UI can be tested and changed without backend migration. |
| Maintainability for one person | 3 | Duplicated flat and nested character fields now require parallel edits. |
| Reuse of existing patterns/dependencies | 2 | Existing FastAPI models, React state, Vitest, and CSS layers are sufficient. |
| Fun / learning value | 2 | A clearer character sheet and catalog-assisted creator are useful within the requested UI scope. |
| Performance / scalability | 1 | A single local roster and household-scale catalog are not scale concerns. |
| Security hardening | 1 | No new trust boundary; retain the existing authenticated character/session APIs. |
| Canonical contract fidelity | 3 | The requirement requires the current backend nested request/read shape and forbids legacy shims. |
| Caller alignment | 3 | Creator, storage, both roster views, combat, panel, campaign, and session creation must agree. |
| Focused UX fit | 2 | The polish must reuse current modal/species/CSS surfaces and preserve established play identity. |

## Considered Options

1. **Canonical nested object everywhere:** use the frontend representation of the
   current `Character` read/request model as local roster state, editor state,
   storage value, display input, and session/campaign payload. Patch nested fields
   directly and preserve complete records on save.
2. **Canonical nested storage with a separate editable draft projection:** store and
   transmit full canonical records, but keep a nested editable subset in React state
   and merge it into the source record before saving.
3. **Status quo flat model plus request adapter:** polish the existing creator but
   retain the flat local shape and map it to backend JSON only in `createSession`.

## Rubric Scoring

Scores are 1 (poor) to 5 (strong); maximum is 115. Each score is grounded in the
current repository.

| Option | Simplicity | Reversibility | Maintainability | Reuse | Fun | Perf | Security | Contract | Callers | UX | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1. Canonical everywhere | 4 — updates existing consumers rather than adding a state layer | 4 — JSON/UI changes are frontend-only and testable | 5 — one shape removes `toCharacterIn` and flat-field duplication | 5 — directly reuses `CharacterResp`, existing species API, React, Vitest and CSS | 3 — focused contract cleanup plus visual polish | 4 — carries one already-loaded object; no added requests | 3 — keeps existing local bearer and validation boundaries | 5 — exact nested identity/progression/HP/ability ownership | 5 — all named callers can share one type and value | 4 — existing creator surfaces remain, with targeted styling | **100** |
| 2. Nested draft projection | 3 — adds merge/reconstruction rules for every editable field | 4 — boundary is localized and frontend-only | 4 — protects full records, but projection and canonical validators can drift | 3 — uses existing state/CSS but introduces another maintained character view | 3 — clear editor design, limited new mechanism | 4 — no network or scale cost beyond current in-memory objects | 3 — same current boundaries | 4 — persisted/transmitted values are canonical, but editor is incomplete | 4 — callers align only after an explicit merge boundary | 5 — draft isolation can be convenient for multi-step editing | **86** |
| 3. Flat plus adapter | 5 — smallest immediate code delta | 5 — existing local workflow remains untouched | 2 — flat and nested names continue to drift across eight consumers | 2 — existing UI is reused, but obsolete mapping and types persist | 2 — visual polish alone leaves the contract defect | 5 — existing one-object behavior | 3 — same existing boundaries, with no improvement | 1 — fails the required canonical nested request/state shape | 1 — local creator, backend roster and session payload remain different models | 3 — can polish controls without data-flow repair | **64** |

## Decision Outcome

Choose **Option 1, canonical nested object everywhere (100/115)**. The frontend's
canonical character type will mirror the backend `Character` read/request wire
shape; no parallel flat domain model, old-field alias, localStorage migration, or
request adapter is authorized. Existing flat local records are not read as canonical
records; the project is pre-launch and the requirement explicitly excludes legacy
support.

- Reshape `frontend/src/lib/character.ts`, roster storage, creator state, panel,
  combat updates, campaign display, `App` handlers, document helpers, API types, and
  session/campaign request callers around nested `identity`, `progression`,
  `hit_points`, and long-name `abilities` fields.
- Derive display summaries (name, level, class, species) from the canonical object
  at the render site; do not persist duplicate convenience fields.
- Preserve unedited backend fields when a creator record is saved by editing the
  loaded canonical object rather than rebuilding a partial character.
- Use `identity.species_slug` for the existing species catalog picker and
  `progression.classes` for class/level. Class assistance may use the existing
  suggestion list and class data surface; do not create a backend class route in
  this frontend-only requirement.
- Define React/state behavior test-first, then execute as one React/TypeScript work
  package. Define CSS-only layout/polish as a second package after behavior is
  stable; reuse `character-creator.css`, `roster.css`, `species-browser.css`,
  `modal.css`, `primitives.css`, and responsive conventions before adding selectors.

The trade is that consumers must use deeper canonical paths instead of convenient
flat aliases, and existing pre-launch browser-local flat saves will be ignored.
That cost is preferable to retaining duplicate state and adapters.

## Consequences

- Positive: creator, local storage, backend roster, display, combat, campaign, and
  session creation can exchange the same current character value.
- Positive: the existing `GET /api/v1/characters` contract can be used directly for
  read-only roster behavior; no backend work or new API dependency is needed.
- Positive: CSS work stays in existing style surfaces and can be reviewed separately
  from React behavior.
- Negative: every flat-field test fixture and consumer must be updated deliberately.
- Risk: a save must not erase unknown/full-sheet fields. Characterization tests for
  canonical round-trips, nested edits, roster persistence, roster display, combat HP
  updates, and session/campaign payloads are required before rewiring.
- Risk: arbitrary stale flat JSON may currently be present in `vox.characters`.
  Treat it as invalid rather than adding the forbidden migration/compatibility path.

## Pattern Impact

- Uses unchanged: PAT-ARCH-005 (accepted) for explicit API models and
  PAT-ARCH-026 (proposed) for one canonical shape with explicit transport
  boundaries.
- No new pattern and no accepted-pattern semantic change is required.

