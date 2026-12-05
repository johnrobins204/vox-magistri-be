---
id: ADR-0026
status: accepted
date: 2026-12-05
requirement: REQ-0042
supersedes: null
superseded_by: null
---

# Persistent Campaign Explorer with notes, browsable reference, and contextual combat

## Context

`frontend/src/App.tsx` currently mounts `CombatTracker` as the Game Tools content,
whose CSS has a `48vh` cap. `WorldEntity[]` is flat but has `kind`, `status`, and
attached lore notes (`app/services/repos.py`, `app/api/v1/world.py`). Rules and creatures
are loaded once by `build_services.py` but lack GET routes. The human-approved decision
therefore supersedes the prior client-only/no-notes interpretation. It triggers ADR
review because viable architectures include durable schema and a retained-view model.

Patterns: accepted PAT-ARCH-002/005/006/008/014/016/017.

## Decision Drivers

Scores are 1 (poor) to 5 (strong); weights total 100.

| Dimension | Weight | Why |
|---|---:|---|
| Simplicity / smallest edit | 14 | Extend current store/read models rather than build a hierarchy subsystem. |
| Reversibility | 12 | Durable notes need a removable additive schema; UI folders should stay virtual. |
| One-person maintainability | 12 | One navigation model and existing endpoint contracts limit bookkeeping. |
| Existing-pattern reuse | 10 | SQLite, FastAPI/pydantic, loaded catalogs, and PAT-ARCH-016 already exist. |
| Fun / learning | 5 | User-visible browsing is worthwhile within hobby scope. |
| Performance / scale | 3 | Lists are household-scale and curated catalogs already load in memory. |
| Extra security hardening | 2 | Preserve sane local-token/read-only boundaries only. |
| Authoritative requirement fit | 32 | Real reference browsing, note assets, stable identity, and staged work are selected. |
| Testability / staged delivery | 10 | Migration, API, navigation, and view transitions need separate gates. |

## Considered Options

1. **Minimal additive assets:** one note table/CRUD in the current store, read-only
   rule/creature routes, a client-derived node model, and retained contextual combat.
2. **Reuse entity `notes`:** make `WorldEntity[]` the only Explorer source; keep attached
   lore notes and slash-only reference access.
3. **Universal persisted tree:** add parent/path/order and materialize all asset types
   into one backend hierarchy.
4. **Status quo:** keep the narrow combat-led rail and World Builder.

## Rubric

| Option | Simplicity 14 | Reversibility 12 | Maintainability 12 | Reuse 10 | Fun 5 | Performance 3 | Security 2 | Requirement fit 32 | Testability 10 | Total |
|---|---|---|---|---|---|---|---|---|---|---:|
| 1. Minimal assets | 4 — one table and small APIs | 4 — additive table; virtual folders | 4 — extends `WorldStore` and API envelopes | 5 — PAT-002/005/006/008/016 | 4 — visible browser plus modest backend | 4 — loaded-once catalogs/full lists fit bounds | 4 — existing token and read-only GET model | 5 — all selected behaviors | 5 — migration/API/node/mode tests are direct | **90.4** |
| 2. Entity notes | 5 — no schema/store edit | 5 — purely frontend | 3 — standalone notes would overload lore | 3 — reuses world reads but no note source | 3 — tree only, little persistence learning | 4 — same existing lists | 4 — existing protections | 2 — no note assets or real rules view | 4 — UI tests easy; note contract absent | **67.0** |
| 3. Universal tree | 1 — parent/order synchronization and polymorphism | 2 — hierarchy migration is hard to undo | 2 — path consistency and refresh rules accrue | 2 — conflicts with PAT-006/014 authority | 4 — interesting but disproportionate | 5 — server can shape tiny tree | 4 — same guards apply | 4 — represents all nodes but exceeds minimum | 3 — hierarchy invariants widen tests | **56.6** |
| 4. Status quo | 5 — no edit | 5 — nothing to roll back | 3 — preserves modal/tracker split and fragmentation | 3 — uses existing code, no Explorer convention | 1 — selected UX absent | 3 — no added work; combat stays fixed | 4 — no new surface | 1 — misses Explorer, reference, and notes | 1 — absent behavior cannot be tested | **52.0** |

## Decision Outcome

Choose option 1 at **90.4/100**. It meets the selected behavior without a universal
hierarchy, at the cost of one additive schema version and typed read-model composition.

Decision detail:

- Keep `id="game-tools"`/`aria-label="Game Tools"` and mount one Campaign Explorer
  controller/root. A combat transition MUST NOT recreate that controller.
- Derive a discriminated node/navigation model from `WorldEntity[]`, `CampaignNote[]`,
  and reference reads. Primary entity sections are dynamic by `WorldEntity.kind`;
  `status` is leaf metadata/filter state. Do not persist folders, paths, or order.
- Add a `campaign_notes` table via PAT-ARCH-008 with only `id`, `session_id`, `title`,
  `content`, `created_at`, and `updated_at`. Add methods to the existing `WorldStore`;
  entity `notes` remains entity lore, not standalone note storage.
- Add minimal named-envelope note CRUD under `/api/v1/world/notes`, using existing
  local-token checks, pydantic limits, fresh copies, and UTC edge models.
- Add read-only named-envelope `/api/v1/reference/rules` and `/creatures` GET routes
  from the existing in-memory models. Do not copy curated data into SQLite/JSON.
- `Rules & Reference` is a real node opening a browsable rail view. This is distinct
  from invoking `/rules` or `/monster`; composer slash actions remain available.
- Notes are fetched assets in the shared navigation model, including selection,
  search, and reload state; they MUST NOT exist only as modal-local drafts.
- Combat MAY fill the content viewport, while the outer rail and Explorer controller
  remain mounted and preserve expansion, selection, and scroll state. Active encounters
  select combat context automatically.
- Use compact VS Code-like density; exact pixels belong in the spec.

## Implementation Sequence and Acceptance Gates

1. **WP-1, Explorer data/navigation:** one stable controller; dynamic kind sections;
   typed node source and selection; rejected-item default; source tests prove identity.
2. **WP-2, notes/rules:** note migration, store/API tests, old-file upgrade, OpenAPI
   update, two read-only reference routes, and reload/navigation tests for both assets.
3. **WP-3, contextual combat:** shared/active-state callback selects full-height combat;
   tests prove Explorer state and outer identity survive transitions.
4. **WP-4, visual polish:** compact density, overflow/focus behavior, and existing
   playboard-accessibility/build gates. Each WP passes before the next starts.

## Consequences

- Positive: one campaign model, real reference browsing, durable standalone notes,
  and no universal hierarchy.
- Negative: one migration and two API surfaces require contract/migration tests; the
  reference UI may fetch full curated lists as allowed by PAT-ARCH-006.
- Trade-off: folders/order are local and virtual; note bodies are durable. Custom
  hierarchy, scale work, and production hardening remain out of scope.
- Risk: hidden views can leak focus; note/session reload and retained navigation need
  explicit tests.

## Pattern Impact

- Uses accepted PAT-ARCH-002/005/006/008/014/016 without mutation.
- PAT-ARCH-017 is human-accepted for persistent explorer identity and retained
  contextual views. SPEC-0031 and all four work packages are approved for
  execution in the sequence above; this finalization adds no feature code.
- No mechanical rule is added.
