---
id: ADR-0071
status: accepted
date: 2026-12-17
requirement: REQ-0102
supersedes: ADR-0069
superseded_by: null
---

# Expand the Compendium across the canonical runtime catalogs

## Context

REQ-0102 expands the Compendium beyond the six-domain scope of ADR-0069. The
runtime now serves 12 paged catalogs. The frontend has domain-specific types,
loading, navigation, and detail rendering; the existing browser already owns
selection and search.

| Fact | Evidence | Consequence |
|---|---|---|
| Runtime dataset allowlist contains exactly 12 names; auxiliary assets are separate | `app/reference/catalogs.py`: `CATALOG_DATASETS`, `MODELS` | Use this closed allowlist, not source snapshots or auxiliary data |
| One GET route serves any allowed dataset with page metadata | `app/api/v1/reference.py`; `CatalogRuntime.page()` | No new backend endpoint |
| Frontend validates and accumulates every page, 200 entries at a time | `frontend/src/shared/lib/api.ts`: `fetchCatalogDataset` | Extend the existing paging client |
| Compendium currently registers six domains and has six typed detail presenters | `domainRegistry.ts`; `types.ts`; `components/ReferenceEntryCard.tsx` | Add aligned types and meaningful domain-specific presentation |
| Navigation and selection are domain-neutral | `Compendium.tsx`; `CompendiumNavigator.tsx`; `CompendiumDetail.tsx` | Preserve existing interaction behavior |

Two or more viable approaches trigger an ADR. No new dependency or accepted
pattern deviation is required. Existing patterns: PAT-ARCH-005, PAT-ARCH-006,
PAT-ARCH-031, PAT-ARCH-032.

## Decision Drivers

Scores are 1–5; weighted totals are `sum(score × weight) / 5`.

| Dimension | Weight | Why it matters |
|---|---:|---|
| Simplicity / smallest-edit fit | 20 | Extend the existing feature |
| Reversibility | 15 | The pre-launch domain set can evolve |
| Maintainability | 15 | One owner maintains the catalog UI |
| Reuse of existing patterns/dependencies | 10 | Paging, typed API, feature and CSS patterns suffice |
| Fun / learning value | 5 | Domain-specific presentation has useful learning value |
| Performance / scalability | 5 | The browser fetches one selected catalog, holding its pages client-side |
| Security hardening | 5 | Read-only catalog boundary; no hardening request |
| Catalog coverage | 15 | All 12 canonical runtime datasets must be browsable |
| Domain-appropriate detail | 10 | New record shapes need useful, truthful detail |

## Considered Options

1. **Extend the existing Compendium.** Add six typed catalog definitions and
   private details; reuse its navigation, search, selection, and paged client.
2. **Build a universal detail schema and renderer.** Adapt all 12 model shapes
   into generic sections and render them through a new abstraction.
3. **Add a second browser for the six new catalogs.** Keep the current browser
   intact and duplicate its browsing UI.
4. **Status quo.** Keep the existing six-domain Compendium.

## Rubric Scoring

| Option | Simplicity | Reversibility | Maintainability | Reuse | Fun | Performance | Security | Coverage | Domain detail | Total |
|---|---|---|---|---|---|---|---|---|---|---:|
| 1. Extend Compendium | 4 — one registry and browser | 5 — feature-local details | 5 — one owner | 5 — reuses current patterns | 4 — concrete typed work | 4 — selected catalog only | 5 — same read-only endpoint | 5 — all 12 | 5 — typed domain details | **94** |
| 2. Universal schema | 2 — adds adapters and renderer | 4 — schema can evolve | 3 — exceptions centralize | 3 — adds absent abstraction | 3 — useful, extra machinery | 4 — same paging | 5 — same boundary | 4 — adapters need maintenance | 3 — obscures domain differences | **65** |
| 3. Second browser | 3 — duplicates composition | 4 — removable separately | 2 — two browser lifecycles | 3 — API reuse only | 2 — repeats navigation | 4 — selected catalog only | 5 — same boundary | 5 — all six additions | 4 — typed details possible | **70** |
| 4. Status quo | 5 — no edit | 5 — nothing to reverse | 3 — current browser cohesive | 4 — retains patterns | 1 — no new work | 5 — no added requests | 5 — same boundary | 1 — only six of 12 | 2 — no detail for six | **70, disqualified** |

## Decision Outcome

Choose **Option 1 (94/100)**. Extend the existing feature's closed domain
registry and typed client-facing models to the 12 names in `CATALOG_DATASETS`;
load each selected domain through the existing all-pages client helper; retain
the shared navigation, search, selection, and detail frame; and render explicit,
domain-appropriate details from corresponding typed fields. Keep details
private to the feature and do not render arbitrary residual objects.

This decision adds no backend route, changes no catalog ingestion, and does not
treat raw inputs, inventory/reconciliation reports, creature narratives, or
other auxiliary data as Compendium domains. PAT-ARCH-006 governs the canonical
runtime catalogs; PAT-ARCH-005 governs the paged API contract; PAT-ARCH-032 and
PAT-ARCH-031 retain feature-barrel and CSS ownership.

## Consequences

- Positive: all runtime catalogs share one searchable, selectable Compendium.
- Positive: pagination and interactions remain in existing client/feature paths.
- Negative: frontend types, details, and regression coverage expand for six domains.
- The human approved this ADR on 2026-12-17.

## Pattern Impact

No pattern is created or changed. This decision uses PAT-ARCH-005,
PAT-ARCH-006, PAT-ARCH-031, and PAT-ARCH-032. PAT-ARCH-032 continues to keep
domain registration, fetch orchestration, and private cards within the feature.
