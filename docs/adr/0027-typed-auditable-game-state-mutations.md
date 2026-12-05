---
id: ADR-0027
status: accepted
date: 2026-12-05
requirement: REQ-0043
supersedes: null
superseded_by: null
---

# Typed, auditable game-state mutations

## Context

[REQ-0043](../requirements/LOG.md) needs one explicit boundary for character and
gameboard changes. `EncounterService` validates with Pydantic, but
`app/services/repos.py::save_encounter` also changes linked character data and no
audit event exists. `Character` has invariant-aware methods; PAT-ARCH-001/002 make
the session store the write boundary and PAT-ARCH-005 supplies typed FastAPI
contracts and the existing local-token check.

## Decision Drivers

Scores are 1–5; weights total 100.

| Dimension | Weight | Why |
|---|---:|---|
| Simplicity / smallest edit | 12 | One maintainer should add one adapter, not a route family. |
| Reversibility | 10 | Additive work must remain stageable and disableable. |
| One-person maintainability | 10 | Validation and dispatch must not drift across routers/tools/stores. |
| Existing patterns/dependencies | 8 | Pydantic v2, FastAPI, `SessionStore`, and PAT-001/002/004/005/008 exist. |
| Fun / learning | 3 | A bounded registry has value; breadth is not justified. |
| Performance / scale | 2 | Household traffic and one SQLite connection make scale irrelevant. |
| Extra security hardening | 3 | Preserve sane token/target checks, not production auth. |
| Domain safety / auditability | 30 | Invariants and linked state/audit must succeed or fail together. |
| Workflow testability | 15 | Workflows need deterministic failure and compensation. |
| API validation / authorization | 7 | Input must be closed and session/target checks centralized. |

## Considered Options

1. **Hybrid single POST:** one mutation endpoint, closed discriminated union, and
   explicit typed-mutator registry.
2. **Typed route per command:** same service/store, but a POST model and route for
   every damage, heal, level-up, and combat command.
3. **Generic patch/replace:** broad character/gameboard JSON through one replacement
   method.
4. **Status quo:** retain encounter-only mutations and defer audit, level-up, and
   workflow support.

## Rubric

| Option | Simplicity 12 | Reversibility 10 | Maintainability 10 | Reuse 8 | Fun 3 | Perf 2 | Security 3 | Safety/audit 30 | Workflows 15 | API/auth 7 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---:|
| 1. Hybrid | 4 — one route plus registry; no route family | 5 — union members add no public paths | 5 — one dispatcher for REST and PAT-004 tools | 5 — uses current Pydantic, FastAPI, DI, and Protocol | 4 — bounded command-registration learning | 4 — one small local dispatch before SQLite | 4 — existing token and central target checks | 5 — closed intent with atomic state/audit | 5 — one registry boundary for failure/compensation tests | 5 — matches PAT-005 `extra="forbid"` models | **96.0** |
| 2. Per-command routes | 3 — repeats route/OpenAPI/error tests per command | 3 — each public path adds contract-removal work | 3 — route coverage/dispatch can drift | 5 — uses the same Pydantic/FastAPI/store boundary | 3 — repeats established route work | 5 — no discriminator lookup | 4 — token checks can be copied per route | 5 — can retain typed atomic mutations | 4 — shared service tests still work, with more route cases | 4 — typed models fit PAT-005 but multiply surfaces | **81.0** |
| 3. Generic patch | 5 — one schema and store method | 3 — broad public shape is hard to narrow | 2 — allowlists/invariants accumulate in one path | 4 — uses JSON-in-SQLite and Pydantic | 2 — little domain modeling | 4 — one document write is cheap | 2 — token cannot prevent unsafe field intent | 1 — violates no-arbitrary-write intent; hides command meaning | 2 — preconditions/compensation are opaque | 2 — shape validation cannot enforce command intent | **46.6** |
| 4. Status quo | 5 — no edit | 5 — no migration | 4 — current `EncounterService` stays small | 5 — preserves accepted code | 1 — no mutation design learning | 5 — no new path | 4 — no new exposure | 1 — no audit or level-up path | 1 — no virtual-DM workflow units | 1 — required API remains absent | **53.4** |

## Decision Outcome

Choose option 1 at **96.0/100**; it preserves typed commands while avoiding route
proliferation.

- Expose exactly `POST /api/v1/sessions/{session_id}/mutations` for game-state
  commands. Existing encounter create/add/remove/advance/end lifecycle routes remain.
- Accept one closed Pydantic v2 discriminated union. Every member rejects extras,
  malformed values, and nulls; unknown discriminators fail before dispatch. No
  generic dictionary, PATCH document, or replacement request is accepted.
- Own one explicit typed-mutator registry in the mutation service. It maps only
  declared members/discriminators to typed handlers; clients cannot select a
  callable, repository method, session/source, or audit metadata.
- Handlers load fresh data, copy and validate domain models, preserve invariants, and
  revalidate results. Callers cannot mutate store-returned dictionaries.
- The service checks session/target linkage, invokes one handler, and commits once.
  The store atomically saves all coupled character/gameboard state and one audit row;
  invariant, validation, serialization, foreign-target, or SQLite failure rolls all
  writes back.
- Audit fields are timestamp, source, command, session/target ids, outcome, and
  bounded reason/error; prompts, tokens, and full payloads are excluded.
- REST uses `require_local_token`. Approved PAT-ARCH-004 workflows use the same
  service; only server-owned context selects source/session. A post-commit external
  step needs named tested compensation only when explicitly approved; atomic
  single-step commands do not invent it.
- WP-4 removes the commandless linked-state shortcut in
  `save_encounter(..., sync_character=True)` rather than bypassing this boundary.

Trade-off: each command adds a union member and registry entry. That is preferable to
more public endpoints or weaker intent. Production identity, retention policy,
multi-user isolation, and an attack engine remain out of scope.

## Consequences

- Positive: one closed HTTP contract, authoritative dispatch, and atomic state/audit.
- Negative: each command adds a model, registry entry, behavior, store contract, and
  OpenAPI tests.
- Risk: compact `Character.level` must reconcile with `CharacterProgression.total_level`
  in WP-1; no implementation is approved here.
- Rollback: disable the endpoint/workflows and revert services; retain an additive
  migration after application rollback.

## Pattern Impact

- Uses accepted PAT-ARCH-001/002/004/005/008 unchanged.
- PAT-ARCH-018 is accepted for the hybrid convention; no mechanical check is added
  before implementation paths exist.
- Human sign-off recorded 2026-12-05: “I accept the ADR-0027 hybrid: one
  session-scoped mutation endpoint using a closed discriminated union and explicit
  typed mutator registry. I accept PAT-ARCH-018. Implementation remains subject to the
  SPEC-0032 work packages.”
