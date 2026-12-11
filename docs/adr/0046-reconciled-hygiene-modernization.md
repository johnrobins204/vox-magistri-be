---
id: ADR-0046
status: proposed
date: 2026-12-11
requirement: REQ-0067
supersedes: null
superseded_by: null
---

# Reconcile hygiene and configuration modernization

## Context

REQ-0067 combines residual cleanup with cross-cutting configuration and FastAPI
lifecycle changes. The tree proves that the work is not one greenfield cleanup:
`config.py` accepts every process environment key, while `main.py` separately
uses unnamespaced `DND_*`; eight Pydantic v1 `Config` blocks remain in
`schemas/v1.py`, with `.dict()` calls in `config.py` and the session route;
`factory.py` still uses `on_event`; and PAT-ARCH-005 requires v2 idioms.
`corpus.txt`, `pack_py.sh`, `app/intelligence/pack_py.sh` and
`app/intelligence/quest_guide.py` still exist, while prior cleanup already
removed `app/tst.py`, aliases, duplicate adjudication and oversized service
extractions. `tests/test_cleanup_surfaces.py` and
`tests/test_code_habits_inventory.py` show that a blind re-audit would duplicate
REQ-0059/0060/0062. Apply PAT-SPEC-001 and preserve the ownership decided by
PAT-ARCH-002/018/020/021/022/023.

| Existing requirement | Genuine overlap | Independent REQ-0067 outcome |
|---|---|---|
| REQ-0011 | Startup/lifespan; server and logging configuration | Replace deprecated lifecycle/config surfaces, but do not redesign startup behavior beyond REQ-0067 evidence |
| REQ-0012 | Named dead/orphan surfaces and demo/config residue | Remove only currently proven residuals using its hygiene inventory |
| REQ-0023 | Exact `Config`, `orm_mode`, `schema_extra` and `.dict()` migration | None by itself; REQ-0067 delivers and links this backlog item without a second migration plan |
| REQ-0039 | No shared backend/config target | Preserve its unrelated active-hero and WIP changes; no feature action here |
| REQ-0062 | Deep audit of repos, mutation and workflow collaborators, aliases and tests | Only close deltas or newly missing core, plus the `messages.py`/configuration/lifespan surfaces absent from its ownership model |

REQ-0066 is a second sequencing constraint: it owns service placement in
`app.state` or lifespan and dependency wiring. REQ-0067 may replace the
deprecated registration mechanism, but must not independently redesign service
ownership while REQ-0066 is in progress.

## Decision Drivers

| Dimension | Weight | Why it matters here |
|---|---:|---|
| Simplicity / smallest-edit fit | 3 | The proven residual should not restart completed cleanup packages. |
| Reversibility | 3 | Prefix adoption, hook conversion and file removal need independently rollbackable diffs. |
| Maintainability for one person | 3 | One prefix, one lifecycle convention and one verified residual inventory remain understandable. |
| Existing patterns/dependencies | 2 | FastAPI, Pydantic v2, pytest/AST guards and PAT-SPEC-001 already suffice. |
| Fun / learning value | 2 | Focused lifecycle/config migration is useful; another architecture sweep is not. |
| Performance / scalability | 1 | No scale need exists; the only runtime effect is configuration parsing. |
| Security hardening | 1 | Filtering process variables is sane configuration isolation, not production hardening. |
| Overlap safety | 3 | REQ-0012/0023/0062 and REQ-0066 already own substantial pieces. |
| Configuration determinism | 3 | `config.py` currently merges arbitrary `PATH`-like process keys as settings values. |
| Behavior preservation | 3 | Pydantic schemas, seeding, routes and lifecycle cleanup must remain observable. |

## Considered Options

1. Delta-only reconciliation: inventory current ownership and callers, then
   adopt one app-prefixed environment namespace, migrate Pydantic/lifecycle
   syntax, and remove/audit only proven residuals.
2. Treat REQ-0067 as a fresh repository-wide cleanup and re-plan all named
   services, dead code, typing and test coverage.
3. Delegate all duplicate clauses back to REQ-0011/0012/0023/0062 and perform
   only an environment-prefix correction under REQ-0067.
4. Leave the backlog as-is and rely on feature delivery review.

## Rubric Scoring

Scores are 1 (poor) to 5 (strong); each cell is grounded in current files.

| Option | Simplicity | Reversibility | Maintainability | Reuse | Fun | Perf | Security | Overlap | Config | Behavior | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1. Delta-only | 4 — edits named residuals in `config.py`, `main.py`, `factory.py`, schemas and proven artifacts | 5 — independent file/removal batches | 5 — one prefix and existing ownership remain | 5 — Pydantic/FastAPI/PAT-SPEC-001 | 3 — bounded modernization | 4 — filters the environment pass once | 3 — avoids accidental foreign-key merging without hardening scope | 5 — explicitly reuses REQ-0012/0023/0062 and waits for REQ-0066 ownership | 5 — removes the current all-environment merge | 5 — targeted tests characterize routes, config and shutdown | **110** |
| 2. Fresh sweep | 2 — repeats completed aliases/extractions | 2 — large coupled deletion and refactor | 3 — might consolidate more, but duplicates governing plans | 3 — can reuse tools but competes with accepted extraction boundaries | 4 — broad cleanup exercise | 3 — no measured gain | 3 — no requested hardening | 1 — conflicts with SPEC-0047/0049 owners | 4 — can fix prefix | 3 — all behavior moves together | **65** |
| 3. Delegate almost all | 3 — small direct scope | 5 — easy rollback | 2 — no single delivery audit of `messages.py` and tests | 4 — follows older plans | 2 — mostly coordination | 3 — prefix-only effect | 3 — no hardening | 4 — avoids duplication but leaves REQ-0067 clauses unclosed | 2 — resolves only one variable family | 4 — old code remains behavior-stable | **78** |
| 4. Status quo | 5 — no edit | 5 — nothing to unwind | 1 — deprecated and orphan surfaces remain | 5 — no new mechanism | 1 — no learning outcome | 5 — unchanged | 3 — foreign env import persists by design | 1 — old plans remain unreconciled | 1 — arbitrary env keys still enter settings | 5 — preserves current behavior | **74** |

## Decision Outcome

Choose option 1 (110 points). Before production edits, freeze the residual
inventory and owner mapping, with PAT-SPEC-001 guards for mechanically checkable
absences. Use one documented `VOX_MAGISTRI` environment prefix for process
configuration; nested settings continue to use the existing double-underscore
separator, and unprefixed variables are not interpreted as settings. Migrate
the remaining Pydantic v1 calls to PAT-ARCH-005's v2 forms and replace
`factory.py` event decorators with one lifespan handler that delegates service
startup/shutdown without taking REQ-0066's service-ownership decision.

Cleanup is limited to artifacts or symbols with current caller/reference
evidence. The service/test audit records whether each hotspot has an uncovered
core defect; it may add characterization coverage, but it does not reopen
REQ-0062 extraction, typing or Protocol work. Sequence any lifespan ownership
change after REQ-0066 has selected it. The trade-off is that REQ-0067 closes
through verified deltas and dependency links rather than one visually complete
cleanup rewrite.

## Consequences

- Positive: one predictable environment namespace prevents unrelated process
  variables from becoming candidate settings.
- Positive: REQ-0023's exact deprecations and REQ-0062's residual service work
  become linked delivery evidence rather than duplicated specifications.
- Positive: `messages.py`, root artifacts and the test suite receive explicit
  pre-delivery coverage without moving accepted store/workflow ownership.
- Negative: old unprefixed environment variables stop configuring the app and
  require a documented migration.
- Risk: deleting a file without a caller/export/behavior check can remove an
  external hobby script; uncertain artifacts remain flagged rather than deleted.
- Follow-up: implementation must stop for human decisions when a named file is
  both live and owned by an in-progress requirement.

## Pattern Impact

Use accepted PAT-SPEC-001 for inventory-before-removal and PAT-ARCH-005 for v2
schema/serialization idioms. Use PAT-ARCH-002/018/020/021/022/023 as unchanged
ownership constraints. No pattern is created or changed.
