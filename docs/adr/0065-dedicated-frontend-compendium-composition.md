---
id: ADR-0065
status: superseded
date: 2026-12-17
requirement: REQ-0095
supersedes: null
superseded_by: ADR-0066
---

# Compose one domain-driven frontend compendium through its feature barrel

## Context

REQ-0095 needs a dedicated, searchable compendium without backend work.
`frontend/src/features/compendium-browser/` already owns a public barrel,
`ReferenceBrowser`, `SpeciesBrowser`, local filtering, and styles. Campaign
Explorer imports the feature through that barrel, while its current reference
navigation exposes only rules and creatures. The API client already exposes
species, classes, weapons, rules, and creatures; the backend also serves
backgrounds, but the frontend lacks its model and client function. All six
catalogs are loaded by `app/services/build_services.py` and exposed by
`app/api/v1/reference.py`. PAT-ARCH-017 requires the Explorer controller to
retain identity and contextual state. This creates multiple viable frontend
composition approaches and therefore triggers an ADR.

## Decision Drivers

Scores are 1–5; weighted totals are `sum(score × weight) / 5`.

| Dimension | Weight | Why it matters here |
|---|---:|---|
| Simplicity / smallest edit | 20 | Extend the existing feature instead of creating another reference subsystem. |
| Reversibility | 15 | Pre-launch navigation and catalog views should remain cheap to reshape. |
| Maintainability for one part-time person | 15 | One domain registry and one public feature surface reduce duplicated loading/filtering UI. |
| Reuse of patterns/dependencies | 10 | PAT-ARCH-017, PAT-ARCH-031, existing API functions, React, and Vitest already provide the needed mechanisms. |
| Fun / learning value | 5 | A coherent generic browser is useful without becoming framework work. |
| Performance / scalability | 5 | Existing full-list reference reads are household-scale; only non-blocking pagination concerns are excluded. |
| Security hardening | 5 | Curated GET-only data needs sane defaults only. |
| Requirement fit | 15 | The UI must expose every currently served reference domain and search within it. |
| Domain discoverability / extension | 10 | The domain set should be declared once and be straightforward to extend without parallel trees. |

## Considered Options

1. **Extend the existing compendium feature with one domain registry and
   contextual controller.** Add a barrel-exported dedicated compendium
   component, select one domain at a time, lazily load through existing client
   functions, and retain the surrounding Campaign Explorer.
2. **Build one standalone all-domains modal.** Fetch all catalogs from an
   app-level modal and keep the current Campaign Explorer rules/creatures view.
3. **Create or extend a separate browser per domain.** Preserve
   `ReferenceBrowser` and `SpeciesBrowser` and add distinct class, weapon, and
   background components.
4. **Status quo.** Keep the two-domain Explorer reference section and current
   character-picker species view.

## Rubric Scoring

| Option | Simplicity | Reversibility | Maintainability | Reuse | Fun | Performance | Security | Fit | Extension | Total |
|---|---|---|---|---|---|---|---|---|---|---:|
| 1. One compendium | 4 — extends `compendium-browser` and the existing clients | 5 — domain registry and contextual state are frontend-only | 5 — one owner replaces parallel catalog controllers | 5 — composes accepted PAT-ARCH-017/031 and the feature barrel | 3 — useful typed composition without speculative infrastructure | 5 — fetches only the selected full list, matching current APIs | 5 — reuses read-only GETs and existing token behavior | 5 — covers all six served domains | 5 — one registry can add a domain without a second navigation model | **94** |
| 2. Standalone modal | 3 — adds another host and lifecycle outside the Explorer | 4 — isolated, but PAT-ARCH-017 retention still must be reconciled | 3 — duplicates a reference launch and loading surface | 3 — can reuse clients but bypasses contextual-workspace ownership | 3 — visible UI with little architectural value | 3 — eager all-domain loading would increase work | 5 — no new external boundary | 4 — is dedicated but leaves an overlapping narrow reference view | 4 — one modal registry is extensible, though a parallel host remains | **70** |
| 3. Per-domain browsers | 3 — each view is small, but six loaders/cards must coordinate | 4 — individual components are removable | 2 — domain-specific duplication is likely because only species currently has a distinct shape | 3 — reuses legacy components but not one composition model | 2 — repetitive rather than a reusable browser exercise | 4 — lazy loading remains possible | 5 — no new exposure | 3 — can satisfy behavior but fragments the dedicated feature | 2 — every new domain needs another browser and nav branch | **60** |
| 4. Status quo | 5 — no edit | 5 — nothing to undo | 3 — current code remains, but ownership is split between Explorer and character flows | 4 — uses the existing two-domain implementation | 1 — no new compendium behavior | 5 — no added requests | 5 — no changed boundary | 1 — omits four served domains | 1 — new domains cannot be browsed centrally | **60** |

## Decision Outcome

Choose **Option 1 (94/100)**. The `compendium-browser` feature will own a
single, domain-driven public component and domain registry, including presentation
metadata and the selected-domain loader/render path. External consumers will
compose it only through `features/compendium-browser/index.ts`; internal helpers
remain private to that feature. Campaign Explorer will open this component as a
retained contextual workspace, satisfying PAT-ARCH-017 rather than creating a
second host.

Search will run client-side over the selected catalog. There is no general
frontend search service suitable for the current typed catalogs:
`searchCampaignExplorerNodes` and `searchCampaignNotes` search campaign assets,
while existing compendium filters are feature-local. The compendium therefore
reuses `getSpecies`, `getClasses`, `getWeapons`, `getRules`, and `getCreatures`;
it requires a frontend-only background model and `getBackgrounds` client
function for the already-existing endpoint. This trades a finite client-owned
domain registry for avoiding a backend discovery API and backend implementation.

CSS remains governed by the current proposed PAT-ARCH-031: a module owned by the
compendium may import itself from its owning component; global imports remain owned
by `frontend/src/index.css`; dependencies point
primitives → semantics → components → modules. No accepted pattern is changed.

## Consequences

- Positive: one dedicated compendium, one barrel boundary, six domains, and one
  retained Explorer instance.
- Positive: no runtime dependency or backend/API mutation is required.
- Negative: the frontend registry must be updated when a catalog becomes
  available; catalog-specific cards still may be needed for truthful fields.
- Backend note, non-blocking: there is no catalog-discovery endpoint or
  server-side catalog search. Full-list GETs already support this frontend-only
  feature, so neither gap is planned here.
- Backend boundary note: `/api/v1/reference/backgrounds` already exists and is
  loaded by the backend. WP-2 completed its frontend-only background read model
  and client adaptation; no backend product change was made.
- Spec routing: React Developer owns a test-first TypeScript/domain-registry and
  structural barrel/export package; CSS Developer owns a separate test-first
  module-ownership package; Python Developer owns any test-first Python
  governance/lint package; documentation/tooling owns the approval, evidence,
  handoff, and blocker-notes package. Packages MUST be self-contained.
- Implementation is specified in
  [SPEC-0084](../specs/SPEC-0084-dedicated-frontend-compendium.md).
- Acceptance record (2026-12-17): the human explicitly accepted this ADR and
  PAT-ARCH-032 together as the sole frontend-only approval gate for REQ-0095.
  No second acceptance gate is required. The gate itself records that
  implementation remains pending; SPEC-0084 now records its later completed
  frontend work and WP-4 evidence. ADR-0066 later superseded only the host
  placement decision; the six-domain, barrel, frontend-only, and CSS decisions
  remain the implemented basis.

## Pattern Impact

Creates PAT-ARCH-032 with `status: accepted` for barrel-owned dedicated frontend
feature composition. Uses accepted PAT-ARCH-017 and the current proposed
PAT-ARCH-031 without changing them. No backend pattern is created or changed.
