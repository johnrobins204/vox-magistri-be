---
id: ADR-0071
status: proposed
date: 2026-12-17
requirement: REQ-0102
supersedes: ADR-0069
superseded_by: null
---

# Expand the Compendium across the canonical runtime catalogs

## Context

REQ-0102 ([requirement record](../requirements/LOG.md#req-0102)) expands the
Compendium beyond the six-domain scope of ADR-0065/0069. This requires a
decision because the existing feature has domain-specific types, loading,
navigation, and detail rendering, while the runtime now serves 12 paged
catalogs. ADR-0069's six-domain/no-domain-addition limit is superseded for the
expanded scope; its semantic-detail approach remains applicable.

| Fact | Evidence | Consequence |
|---|---|---|
| Runtime dataset allowlist contains exactly 12 names; auxiliary assets are separate | `app/reference/catalogs.py`: `CATALOG_DATASETS`, `MODELS` | Use this closed allowlist, not source snapshots or auxiliary data |
| One GET route serves any allowed dataset with page metadata | `app/api/v1/reference.py`; `CatalogRuntime.page()` | No new backend endpoint is implied |
| Frontend already validates and accumulates every page, 200 entries at a time | `frontend/src/shared/lib/api.ts`: `fetchCatalogDataset` | Extend the existing paging client, not add another pagination path |
| Compendium currently registers six domains and has six typed detail presenters | `domainRegistry.ts`; `types.ts`; `components/ReferenceEntryCard.tsx` | Additional domains need aligned types and meaningful domain-specific presentation |
| Existing navigation and selection are domain-neutral | `Compendium.tsx`; `CompendiumNavigator.tsx`; `CompendiumDetail.tsx` | Preserve their state and interaction behavior |

Two or more viable approaches trigger an ADR. No new dependency or accepted
pattern deviation is required. Existing patterns: PAT-ARCH-005, PAT-ARCH-006,
PAT-ARCH-031, PAT-ARCH-032.

## Decision Drivers

Scores are 1–5; weighted totals are `sum(score × weight) / 5`.

| Dimension | Weight | Why it matters here |
|---|---:|---|
| Simplicity / smallest-edit fit | 20 | Extend the existing feature for a solo developer |
| Reversibility | 15 | The pre-launch domain set and presentation can evolve |
| Maintainability | 15 | One person owns all catalog UI and models |
| Reuse of existing patterns/dependencies | 10 | Existing runtime paging, typed API, feature and CSS patterns suffice |
| Fun / learning value | 5 | Domain-specific presentation is useful learning without dominating |
| Performance / scalability | 5 | The existing browser fetches one selected catalog, but holds its pages client-side |
| Security hardening | 5 | Read-only catalog boundary; no production hardening requested |
| Catalog coverage | 15 | Every one of the 12 canonical runtime datasets must be browsable |
| Domain-appropriate detail | 10 | Six new record shapes need useful, truthful detail, not generic dumps |

## Considered Options

1. **Extend the existing Compendium.** Add the six missing typed catalog
   definitions/loaders and private domain-appropriate details; reuse its
   navigation, search, selection, and paged client helper.
2. **Build one universal detail schema and renderer.** Adapt all 12 model
   shapes into generic sections and render them through one new presentation
   abstraction.
3. **Add a second browser for the six new catalogs.** Keep the current
   six-domain feature intact and provide a separate UI for the additions.
4. **Status quo.** Keep the existing six-domain Compendium.

## Rubric Scoring

| Option | Simplicity | Reversibility | Maintainability | Reuse | Fun | Performance | Security | Coverage | Domain detail | Total |
|---|---|---|---|---|---|---|---|---|---|---:|
| 1. Extend Compendium | 4 — one registry and shared browser already exist | 5 — registry and private presenters are feature-local | 5 — one owner retains loading and selection state | 5 — reuses `fetchCatalogDataset`, navigator and feature patterns | 4 — adds concrete typed domain work | 4 — one domain at a time, though all its pages are accumulated | 5 — existing read-only endpoint only | 5 — closed runtime allowlist has all 12 | 5 — matches new types to their own detail views | **94** |
| 2. Universal schema | 2 — adds adapters and a renderer beyond current typed details | 4 — schema can evolve but all adapters depend on it | 3 — one-use abstraction centralizes domain exceptions | 3 — reuses the shell but adds a schema absent from current feature | 3 — meaningful work, with extra machinery | 4 — same selected-domain paging | 5 — no boundary change | 4 — can include 12 only if every adapter is maintained | 3 — common sections obscure differences among models | **65** |
| 3. Second browser | 3 — duplicates an existing browser composition | 4 — the additional feature can be removed separately | 2 — two domain registries and browser lifecycles to maintain | 3 — can reuse API helpers, but not the existing domain wiring | 2 — repeats existing navigation work | 4 — can fetch one selected catalog | 5 — no boundary change | 5 — can register all six additions | 4 — separate typed detail views remain possible | **70** |
| 4. Status quo | 5 — no edit | 5 — nothing to reverse | 3 — current six-domain UI remains cohesive | 4 — retains existing feature and client patterns | 1 — no new domain work | 5 — no added requests | 5 — no boundary change | 1 — current registry has six of runtime's 12 | 2 — no detail for six required domains | **70, disqualified** |

## Decision Outcome

Choose **Option 1 (94/100)**. Extend the existing feature's closed domain
registry and typed client-facing models to the 12 names in
`CATALOG_DATASETS`; load each selected domain through the existing all-pages
client helper; retain the shared navigation, search, selection, and detail
frame; and render explicit, domain-appropriate details from the corresponding
typed fields. Keep domain details private to the feature and do not render
arbitrary residual objects. The trade-off is six more typed detail
presentations, in exchange for one browsing and interaction model.

This decision does not add a backend route, change catalog ingestion, or treat
raw inputs, inventory/reconciliation reports, creature narratives, or other
auxiliary data as Compendium domains. PAT-ARCH-006 governs the canonical
runtime catalogs; PAT-ARCH-005 governs the existing paged API contract;
PAT-ARCH-032 and PAT-ARCH-031 retain feature-barrel and CSS ownership.

## Consequences

- Positive: all runtime catalogs share one searchable, selectable Compendium.
- Positive: pagination and existing behavior remain owned by current client and feature wiring.
- Negative: frontend types, domain details, and regression coverage expand for six domains.
- Follow-up: implementation is blocked until this proposed ADR is explicitly accepted.

## Pattern Impact

No pattern is created or changed. The decision uses PAT-ARCH-005, PAT-ARCH-006,
PAT-ARCH-031, and PAT-ARCH-032. PAT-ARCH-032 continues to keep domain
registration, fetch orchestration, and private cards within the feature; no
new reusable abstraction has a second call site.
