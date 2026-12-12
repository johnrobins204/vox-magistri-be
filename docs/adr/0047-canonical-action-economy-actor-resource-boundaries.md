---
id: ADR-0047
status: proposed
date: 2026-12-11
requirement: REQ-0068
supersedes: null
superseded_by: null
---

# Canonical Action-Economy Actor and Resource Boundaries

## Context

REQ-0068 addresses defects and overlap in the implemented action-economy
aggregate. `action_economy_resolutions._source` prefers `character` whenever
both inputs exist, while `ActionEconomyService` loads the session character
before resolving participant ownership. The current in-memory path can
therefore apply the session character to an unlinked NPC. `PersistentEconomyProfile`
duplicates spellcasting, proficiencies, checks/saves, combat stats and resources
that already have richer `Character` submodels or belong in a single resource
model. The 24 KB service also mixes store loading, pure copying/resolution and
commit orchestration, and exposes `**kwargs` aliases.

ADR triggers: the choice changes persisted character/participant shapes and
crosses model, service, workflow and store boundaries; multiple viable designs
exist. This refines the proposed aggregate from
[ADR-0031](./0031-server-owned-action-economy.md) without changing its atomic
commit or non-narrating ownership.

## Decision Drivers

Scores are 1–5; weighted total = sum(weight × score / 5).

| Dimension | Weight | Why it matters here |
|---|---:|---|
| Simplicity / smallest-edit fit | 15 | Reuse existing Pydantic character and encounter documents. |
| Reversibility | 15 | Stored JSON and receipt behavior already exist. |
| Maintainability for one person | 15 | Actor ownership and mechanics must have one readable path. |
| Reuse of existing patterns/dependencies | 10 | PAT-ARCH-008, 021 and 026 already define boundary migration and ownership. |
| Fun / learning value | 5 | Focused typed domain cleanup has value; infrastructure has little. |
| Performance / scalability | 2 | Plans copy small in-process documents; no scale requirement exists. |
| Security hardening | 2 | This is a correctness boundary, not a new trust boundary. |
| Behavior preservation | 18 | Existing API/receipt and full Python-suite behavior must remain observable. |
| Actor/resource integrity | 18 | A wrong owner or duplicated resource state can spend or recharge the wrong value. |

## Considered Options

1. **Typed actor resolution plus canonical domain models and pure executor.**
   Resolve exactly one `Character` or `NPCProfile` from the participant link;
   move canonical mechanics to `Character`, give `NPCProfile` sufficient typed
   mechanics, share one persistent-resource model, migrate legacy JSON at the
   persistence boundary, and split pure plan execution from store orchestration.
2. **Service-local participant guard over the current dual shapes.** Select
   `character` or `npc_profile` in `ActionEconomyService`, but retain the
   duplicating `PersistentEconomyProfile` and dictionary resource/resolution
   branches.
3. **Normalized resource/actor persistence.** Add SQLite resource and actor
   tables/repository methods while retaining an adapter to the current JSON
   encounter and receipt contracts.

## Rubric Scoring

| Dimension | Option 1 | Option 2 | Option 3 |
|---|---|---|---|
| Simplicity 15 | 4 — edits current models/service boundaries, not storage schema | 3 — guard is small, but every resolver remains dual-shaped | 2 — requires migration, repository methods and JSON joins |
| Reversibility 15 | 4 — one boundary decoder can preserve the old JSON contract | 5 — no persisted-shape change | 2 — relational rows outlive code rollback |
| Maintainability 15 | 5 — exactly one actor and one owner for each mechanic | 2 — duplicates and `dict[str, Any]` branches remain | 3 — typed tables, but more synchronization surfaces |
| Reuse 10 | 5 — uses current Pydantic types, JSON store and PAT-008 migration discipline | 4 — reuses current paths without using PAT-026 cleanup | 2 — adds a second persistence representation |
| Fun 5 | 3 — bounded modeling and copy-first execution work | 2 — mostly defensive branching | 4 — more data-modeling work than required |
| Performance 2 | 5 — same copied-document transaction | 5 — same paths | 3 — additional local reads/writes |
| Security 2 | 3 — no new boundary | 3 — no new boundary | 4 — stronger DB typing, with no stated security need |
| Behavior 18 | 4 — characterization plus explicit wire/storage projections can retain outputs | 5 — least observable change | 3 — adapter must reproduce all current JSON responses |
| Integrity 18 | 5 — link-derived actor prevents fallback; one resource shape removes ambiguity | 2 — the fallback can be fixed, but mechanics still have competing owners | 5 — explicit rows enforce ownership at higher cost |
| Weighted Total | **87.6** | **68.4** | **60.6** |

## Decision Outcome

Choose option 1. Session orchestration resolves a `plan.actor_id` participant and
produces exactly one typed actor: a linked actor requires the session
`Character`; an unlinked actor requires that participant's `NPCProfile`.
No resolver may receive both or infer ownership by non-null order. A linked
participant without a character, or an unlinked participant without a profile,
fails closed. The same rule applies to movement, checks, saves, spells,
resources and turn-boundary recharge.

`Character` is the owner of character-only mechanics already represented by its
typed ability, progression, proficiency, skill and spellcasting submodels.
`NPCProfile` composes the subset needed for the same resolution. One
`PersistentResourceState` model represents limited-use features and inventory
charges for both actor kinds; `PersistentEconomyProfile` no longer duplicates
actor mechanics. Public/session JSON keeps its current observable shape unless
the accepted ADR changes that contract, so legacy field dictionaries are
decoded and projected at the store/service boundary, not interpreted
throughout resolution.

Separate the service into:

1. session preparation: load/validate encounter and character, resolve actor and
   initialize copied transient state;
2. pure typed preview/execution: consume copied `EncounterState`, actor and
   validated plan, returning copied results without store access or legacy
   dictionaries;
3. commit orchestration: apply end-turn/pending effects and atomically persist
   encounter/character/audit through the existing mutation transaction.

Remove `character_profile`/`npc` kwargs aliases, duplicate module wrappers and
delegating helpers only after characterization proves all current callers and
observable forms are covered. The trade-off is a focused persisted-shape
cleanup and explicit migration work instead of the smaller guard-only fix.

## Consequences

- Positive: wrong actor fallback and competing resource owners become
  unrepresentable; pure execution can be tested without a session store.
- Positive: current `SessionStore.commit_mutation` transaction and workflow
  boundaries remain unchanged.
- Negative: implementation needs characterization fixtures for old character
  JSON, resource dictionaries and current resolution results.
- Constraint: the decoder must read existing `economy_profile` spell/resource/
  proficiency/check/combat shapes at the persistence boundary and emit current
  session and receipt forms; removing every compatibility alias in one pass is
  not required where it risks an observable change.
- Constraint: no production schema, API, route or receipt behavior changes are
  part of this architecture stage. The spec must split model migration, actor
  resolution, pure execution and orchestration cleanup into small test-first
  Python packages.

## Pattern Impact

Refines proposed PAT-ARCH-021; it remains `status: proposed`. Uses proposed
PAT-ARCH-026 for canonical ownership and accepted PAT-ARCH-008 for boundary
migration discipline. No accepted pattern is changed.
