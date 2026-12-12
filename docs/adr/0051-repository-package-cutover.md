---
id: ADR-0051
status: accepted
date: 2026-12-12
requirement: REQ-0074
supersedes: null
superseded_by: null
---

# Complete the SQLite repository-package cutover behind one facade

## Context

`app/main.py` still builds production repositories from
`app/services/repos.py`, while `app/repos/db.py` and the old store each own
connection, lock, migration and close paths. The new domain modules import a
deleted `app.services.repo_helpers` even though
`app/repos/repo_helpers.py` exists. Current regressions and the pattern linter
still target the monolith; the new repositories have no direct suite.

An ADR is required: multiple cutover shapes are viable, accepted PAT-ARCH-002
must describe the new physical owner, and an early production switch can
damage migration, recovery or turn atomicity.

## Decision Drivers

Scores are 1–5; weighted total = sum(weight × score / 5).

| Dimension | Weight | Why it matters here |
|---|---:|---|
| Simplicity / smallest-edit fit | 15 | Finish the existing split; add no framework. |
| Reversibility | 10 | Keep production on one tested implementation until final deletion. |
| Maintainability for one person | 14 | Give persistence ownership one obvious home. |
| Reuse of patterns/dependencies | 10 | Keep SQLite, the ladder, Protocols and Pydantic. |
| Fun / learning value | 3 | Bounded composition is useful; generic units of work are not. |
| Performance / scalability | 2 | The household workload already shares one connection; no scale target is requested. |
| Security hardening | 1 | No new route or trust boundary; sane rollback and close behavior are sufficient. |
| Behavioral fidelity | 18 | Preserve recovery, session/message, copy and atomic contracts. |
| Cutover testability | 15 | Direct package and factory regressions must precede deletion. |
| Atomic ownership | 12 | Turn/state/message/audit writes still share one transaction. |

## Considered Options

1. **Composed facade:** four domain repositories share one `SqliteDatabase`;
   one thin `SqliteSessionStore` preserves the current Protocol, then production
   imports it and the monolith is deleted last.
2. **Direct injection:** update every collaborator to separate session,
   message, turn and world repositories sharing a database handle.
3. **Status quo:** keep production on `app/services/repos.py`.

## Rubric Scoring

Each cell uses verified repository facts; totals are out of 100.

| Dimension | Option 1 | Option 2 | Option 3 |
|---|---|---|---|
| Simplicity 15 | 4 — reuse six existing modules plus one facade | 2 — rewrite many callers and Protocols | 5 — no edit |
| Reversibility 10 | 5 — test packages before the import switch and deletion | 3 — reversible, but spread across many callers | 5 — current code stays |
| Maintainability 14 | 5 — one DB owner and testable domain modules replace the 1,400-line class | 4 — clear domains, but callers coordinate transactions | 1 — duplicate lifecycle ownership remains |
| Reuse 10 | 5 — keeps SQLite, Protocols, ladder and helpers | 3 — discards the broad `SessionStore` boundary | 4 — retains production code |
| Fun 3 | 4 — bounded composition | 5 — broad repository redesign | 1 — no outcome |
| Performance 2 | 5 — retains one connection and lock | 4 — adds coordination objects | 5 — unchanged path |
| Security 1 | 4 — no new boundary; one rollback/close owner | 3 — more injected handles | 4 — unchanged boundary |
| Behavioral fidelity 18 | 5 — preserves the Protocol and same-file world behavior | 2 — no single stable turn/message contract | 4 — existing path has regression coverage |
| Cutover testability 15 | 5 — direct tests can gate production wiring | 3 — larger service-wide integration matrix | 1 — broken new imports stay untested |
| Atomic ownership 12 | 5 — `commit_turn` already uses one DB transaction | 3 — callers must preserve shared-transaction discipline | 5 — old `commit_turn` is transactional |
| **Weighted total** | **96.2** | **57.8** | **68.6** |

## Decision Outcome

Choose option 1 at **96.2/100**. One `SqliteDatabase` backs a thin
`SqliteSessionStore` facade returned as both session and world store, preserving
PAT-ARCH-001 and ADR-0010. It alone owns connection setup, locking, migrations,
recovery and close; domain repositories delegate and helpers remain pure.

Stage independently testable work for helpers/imports, shared DB, session/
message, turn/world atomicity and copies, then production wiring and deletion.
Direct repository tests and the existing migration, recovery, workflow and
factory regressions MUST pass before `app/services/repos.py` is removed. No
compatibility alias or dual factory remains.

The trade-off is a broad facade for the broad `SessionStore` Protocol. It avoids
widening dozens of callers while decomposing the implementation.

## Consequences

- Positive: one physical SQLite owner, independently tested domain repositories,
  and unchanged service/protocol call sites.
- Positive: `commit_turn` keeps one transaction and reads retain fresh JSON copies.
- Negative: the facade contains delegation methods for the full legacy Protocol
  until a separate requirement deliberately narrows collaborators.
- Follow-up: check that only `app/repos/db.py` owns the DB lifecycle and
  production imports `app.repos`; retain migration/recovery facade coverage.

## Pattern Impact

No new pattern is needed; PAT-SPEC-001 governs the test-first cleanup.
PAT-ARCH-001 needs an approved path-only example update. PAT-ARCH-002 needs
human sign-off to make one shared `SqliteDatabase` own the connection, lock,
migration/recovery and close, with its linter/INDEX moved to `app/repos/db.py`.
PAT-ARCH-008 needs an approved owner-path example update. No accepted pattern
file or linter is changed here.

Human approval: the human approved this ADR and the PAT-ARCH-001,
PAT-ARCH-002, PAT-ARCH-008 and INDEX path/owner amendments.
