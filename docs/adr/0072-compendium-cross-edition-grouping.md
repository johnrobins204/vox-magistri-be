---
id: ADR-0072
status: accepted
date: 2026-12-18
accepted: 2026-12-18
requirement: REQ-0103
supersedes: null
superseded_by: null
---

# Group Compendium editions behind one metadata-derived navigator item

## Context

[REQ-0103](../requirements/LOG.md#req-0103) changes the grouping chosen by
[ADR-0067](./0067-compendium-grouped-navigator-detail-frame.md) and the
12-domain coverage accepted by
[ADR-0071](./0071-expand-compendium-to-all-runtime-catalogs.md). The existing
Compendium is a frontend-only grouped disclosure navigator; rule groups are
currently edition buckets, or initials when a bucket exceeds 40 entries
(`navigatorModel.ts`).

[SPEC-0092](../specs/SPEC-0092-compendium-cross-edition-grouping.md) owns the
coordinated implementation evidence and handoff.

An ADR is required: at least two implementation approaches are genuinely
viable, and the accepted ADR-0067 grouping clause will need explicit human
supersession/refinement before implementation.

| Fact | Evidence | Consequence |
|---|---|---|
| 12 canonical paged catalogs; no new endpoint | `catalogs.py`; `domainRegistry.ts` | Project the already-loaded selected catalog |
| 8,630 records and 283 rules | `_catalog-manifest.json` | Grouping is bounded by the existing one-catalog load |
| Every catalog record exposes canonical `id`, `name`, `source`, `source_key`, `edition` and provenance/third-party fields where modeled | `frontend/src/types.ts`; `app/reference/*.py` | A grouping projection can be pure and use only served metadata |
| `source_key` is deliberately unique within a dataset and qualified by source, not a cross-edition logical id | `CatalogRuntime` validation in `catalogs.py`; paired keys such as `srd_*` and `srd-2024_*` in JSONL | The exact cross-edition identity algorithm cannot be inferred safely from `source_key` alone |
| Rules have document-qualified names/keys but no explicit logical-id, parent-topic, or taxonomy field | `app/reference/rules.py`; `rules.jsonl` | The semantic rule taxonomy requires a human-approved mapping, not hidden UI invention |
| Selection/search/focus/panes/source filtering are feature-local; React/CSS ownership is split | `Compendium.tsx`; PAT-ARCH-032; PAT-ARCH-031 | Preserve the frame; React owns behavior, CSS only new visual hooks |

## Decision Drivers

Scores are 1-5. Weighted total = sum(score × weight) / 5, maximum 100.

| Dimension | Weight | Why it matters here |
|---|---:|---|
| Simplicity / smallest edit | 20 | Solo, part-time; one existing feature should change |
| Reversibility | 10 | Grouping identity is pre-launch and likely to be refined |
| Maintainability | 15 | One person must understand and test grouping/fallback rules |
| Existing patterns/dependencies | 10 | PAT-ARCH-031/032 and current pure model/Vitest stack suffice |
| Fun / learning | 5 | Useful but subordinate |
| Performance | 5 | One selected catalog is already loaded; scale is not a driver |
| Security | 5 | Read-only local catalogs; preserve sane defaults only |
| Metadata fidelity and edition truth | 15 | Identity/edition sets must be canonical; no combined prose |
| Requirement fit / human-gated semantics | 15 | Identity, taxonomy and fallback choices are explicit MUSTs |

## Considered Options

1. **Feature-local canonical projection.** Build pure logical-item/semantic
   group models from served fields, retaining raw entries as edition variants.
   React detail switches the selected variant.
2. **Ingested logical metadata.** Add logical-id/taxonomy fields or a crosswalk
   during ingest, updating models and wire contracts.
3. **Backend grouped endpoint.** Add and consume a server-owned projection.
4. **Status quo.** Keep one navigator row per catalog record and current
   edition/initial grouping.

## Rubric Scoring

| Dimension | 1. Feature projection | 2. Ingested metadata | 3. Backend endpoint | 4. Status quo |
|---|---|---|---|---|
| Simplicity | 4 — extends existing model/private React | 2 — ingestion plus 12 model/client contracts | 1 — new route/service projection | 5 — no edit |
| Reversibility | 5 — private/removable projection | 2 — coordinated generated-shape reshape | 2 — another contract surface | 5 — nothing to undo |
| Maintainability | 4 — pure feature-local mapping/tests | 4 — explicit but spans ingest/models/runtime | 3 — split backend/frontend | 2 — duplicate edition hierarchy remains |
| Reuse | 5 — reuses registry, paging, frame, Vitest and CSS module | 3 — reuses ingest pipeline but needs model changes | 3 — reuses API machinery, not existing navigator model | 5 — unchanged |
| Fun | 4 — focused semantic projection problem | 5 — richer metadata design | 3 — mostly route plumbing | 1 — no work |
| Performance | 4 — one selected catalog already paged into memory | 4 — precomputed fields are cheap but ingestion scope grows | 4 — grouped result can be bounded, yet duplicates fetch machinery | 5 — no added computation |
| Security | 5 — no boundary change | 5 — local build-time files only | 3 — new external read contract | 5 — unchanged |
| Metadata fidelity/truth | 4 — raw canonical variants remain intact and editable strategy is testable | 5 — explicit logical metadata is strongest if human-curated | 4 — server can preserve variants but mapping source still must exist | 1 — no same-item identity or toggle |
| Requirement fit | 5 — grouping, variants, fallback, no combined prose | 3 — needs separately accepted shape change | 2 — exceeds frontend boundary | 1 — fails MUSTs |
| **Weighted total** | **88** | **68** | **51** | **63, disqualified** |

## Decision Outcome

Choose **Option 1 (88/100)**. A pure Compendium projection maps raw entries to
logical navigator items containing raw edition variants. The navigator selects
one item; detail renders one variant plus an accessible edition control. Search
matches retained variants while selection, focus, responsive panes and lazy
loading remain unchanged.

Rules MUST use a reviewed `source_key` topic-to-group map, with unmapped
entries under `Other rules`. Cross-edition grouping applies to every domain
where records provide reliable matching metadata. A domain or record without
reliable matching metadata remains visible under the existing behavior;
fallback MUST not drop raw entries. This is a reversible frontend decision. It
trades away explicit canonical metadata at ingest time, which is cleaner in the
abstract but has no current field and would change backend/dataset contracts
beyond this increment.

These choices are human-accepted:

| Human decision | Accepted decision |
|---|---|
| Cross-edition identity | Per-domain tested match on normalized `name` plus canonical source/document metadata; never merge third-party records without an explicit map |
| Rules taxonomy | Reviewed `source_key` topic-to-group map; unmapped entries use `Other rules` |
| Scope beyond rules | Every domain where records provide reliable matching metadata; retain lossless fallback elsewhere |
| Edition labels/order | Served edition/document metadata with deterministic metadata order; never infer year from display `source` |

The complete human-approved `source_key` topic-to-group table is:

| Group | Exact `source_key` topics |
|---|---|
| Combat | `actions-in-combat`, `attacking`, `combat`, `combat-sequence`, `mounted-combat`, `movement`, `damage-and-healing` |
| Characters | `abilities`, `alignment`, `backgrounds`, `create-your-character`, `inspiration`, `multiclassing`, `race`, `the-six-abilities` |
| Checks and Rolls | `d20-tests`, `proficiency` |
| Exploration | `between-adventures`, `environment`, `exploration`, `social-interaction`, `traps` |
| Equipment | `armor`, `coins`, `expenses`, `mounts-and-vehicles`, `objects`, `weapons` |
| Magic | `magic-items`, `spellcasting` |
| Monsters | `monsters` |
| Hazards and Conditions | `diseases`, `madness`, `poisons` |
| Cosmology | `pantheons`, `planes` |
| Other rules | Any unmapped topic (fallback) |

Human acceptance of these exact four decisions and the encoded taxonomy was
recorded on 2026-12-18 with no reinterpretation or correction. Implementation
MUST use the recorded substance. This ADR explicitly refines the grouping
clause of ADR-0067 for REQ-0103/SPEC-0092; it does not supersede or rewrite
ADR-0067, whose detail-frame and other accepted decisions remain in force.

## Consequences

- Positive: one logical item, exact edition content, no backend/dependency
  change, and lossless ambiguous-data fallback.
- Negative: mapping fixtures and fallback tests become Compendium-owned behavior;
  the approved identity/taxonomy table must be revisited when metadata changes.
- React Developer owns pure models, projection, edition selection and Vitest
  tests first. CSS Developer separately owns only the control/grouping hooks
  and responsive/accessibility styling required by the React contract.
- No merged rules text, backend shape change, data loss or production-hardening
  scope is allowed.
- ADR acceptance is required before implementation; the coordinated test-first
  React and CSS packages are defined by SPEC-0092.

## Pattern Impact

Uses accepted PAT-ARCH-031 and PAT-ARCH-032 without semantic change. Uses the
file-canonical/read-only principles of PAT-ARCH-006 but does not alter it. No
new pattern is proposed. Acceptance of this ADR authorizes refinement of the
grouping choice in ADR-0067 for REQ-0103, not a silent edit to that accepted
record.
