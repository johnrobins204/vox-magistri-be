---
id: SPEC-0070
requirement: REQ-0078
adr: null
status: draft
date: 2026-12-12
---

# Repository helper characterization and simplification

## 1. Requirement

[REQ-0078](../requirements/LOG.md#req-0078). ADR: none.

- No ADR is required; retain the existing repository architecture and leave
  PAT-ARCH-002 unchanged.
- Inventory helper names and current repository consumers before editing the
  helper implementation; add focused behavior tests first.
- Keep the helper's current observable results, validation errors and caller
  contracts; limit edits to the four scoped files below.
- Apply PAT-SPEC-001 as test-first cleanup guidance. The approved scope names no
  structural invariant, so do not add a structural check.

## 2. Test Spec

Run the focused Python regression set with
`./venv-dnd-server/bin/python -m pytest tests/test_repo_helpers.py tests/test_sqlite_store.py tests/test_turn_store.py`.
WP-1 tests are added and pass against the pre-refactor helper implementation
before WP-2 edits `app/repos/repo_helpers.py`. Assertions distinguish meaningful
outputs, branches and invalid inputs; compare decoded JSON/data rather than
incidental serialization formatting where formatting is not part of behavior.

### WP-1

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-1.1 | Project representative message, entity, note, audit, committed-turn and display rows, including nullable evidence/canon and naive/aware ISO timestamps | Projections contain the expected fields and values, use UTC-aware datetimes, preserve nullable/boolean semantics, and decode nested JSON into independently mutable results | `tests/test_repo_helpers.py` |
| T-1.2 | Exercise JSON copying, draft validation/update, commit-identity resolution, and character/encounter/economy preparation with valid, missing, `None`, wrong-type and over-limit inputs | Copies do not alias their inputs; draft updates preserve omitted values and advance revision once; identity fallback precedence is correct; typed preparations return their expected JSON shape and invalid inputs raise `ValueError` | `tests/test_repo_helpers.py` |
| T-1.3 | Exercise audit validation and target ownership for character, encounter and economy targets, including incomplete/unknown fields and missing or mismatched targets | Valid bounded audit data is accepted; required/invalid audit data and unsupported, absent or foreign targets raise `ValueError` | `tests/test_repo_helpers.py` |
| T-1.4 | Exercise entity/note update preparation, metadata merge/revision preparation, session-state update construction, generic update construction and entity-list query construction with optional filters | Only supplied update values are transformed, timestamps are applied, metadata is merged without losing existing keys, changed content appends one revision, SQL clauses and parameter order match the requested filters, and encounter state is included only when supplied | `tests/test_repo_helpers.py` |
| T-1.5 | Prepare a committed-turn message bundle with default and explicit final intent/receipt data, nested tool effects and audit timestamp; exercise invalid and oversized payloads | Stable identity-derived ids and metadata are produced; declaration/evidence fallbacks and explicit values are preserved; committed effects are unique copies; audit datetimes serialize; invalid content/evidence or size limits raise `ValueError` | `tests/test_repo_helpers.py` |
| T-1.6 | Exercise SQLite URL parsing and committed-turn display validation for supported/unsupported URLs, allowed statuses, nullable fields and length boundaries | Supported paths, including memory URLs, are returned exactly; unsupported URLs and invalid display status/value/length inputs raise `ValueError`; valid boundary values are accepted | `tests/test_repo_helpers.py` |
| T-1.7 | Run existing SQLite message/repository and turn draft/commit regressions | Existing persisted message projections, metadata/revision behavior, draft updates, commit/replay behavior and copy isolation remain unchanged | `tests/test_sqlite_store.py`, `tests/test_turn_store.py` |

### WP-2

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-2.1 | Re-run helper cases for row projections, JSON/draft/state preparation, audit validation/ownership, update and query construction, committed-turn bundles, SQLite URL parsing and display validation | Fields, decoded values, timestamps, independent copies, fallback/merge behavior, SQL and parameter order, accepted boundaries, and expected `ValueError` failures remain unchanged | `tests/test_repo_helpers.py` |
| T-2.2 | Run SQLite session/message and turn draft/commit repository regressions, including copy isolation, message metadata/revisions, draft revision/lifecycle, commit replay and failure rollback | Repository reads and writes preserve their existing results and errors; repeated reads/results remain independent; replay remains idempotent and failed commits leave no partial state | `tests/test_sqlite_store.py`, `tests/test_turn_store.py` |

## 3. Work Packages

### WP-1: Add mutation-sensitive helper characterization
- **Code-writer:** Python Developer
- **Files:** `tests/test_repo_helpers.py`, `tests/test_sqlite_store.py`,
  `tests/test_turn_store.py`.
- **Inputs:** `app/repos/repo_helpers.py` is the current helper implementation.
  Repository consumers in `app/repos/db.py`, `sessions.py`, `messages.py`,
  `turns.py`, `world.py` and `__init__.py` define its current callers. Existing
  helper tests cover imports, JSON copying and partial message/entity/turn
  projections; SQLite and turn-store suites already cover broader persistence
  behavior.
- **Outputs:** Inventory the helper functions and consumer references, then
  extend focused direct behavior coverage in `tests/test_repo_helpers.py`.
  Strengthen or add only relevant integration assertions in the two existing
  repository suites where a helper contract is observable through its caller.
  Do not edit production code in this package.
- **Acceptance criteria:** Tests cover the row projections, JSON/draft/state
  preparation, audit validation/ownership, update/query construction,
  committed-turn bundle, URL parsing and display validation outcomes described
  in this package's Test Spec. Assertions distinguish key valid, optional,
  boundary and invalid cases and fail if those behaviors are changed. All new
  tests pass against the unmodified helper module, and the relevant existing
  SQLite and turn-store tests pass. No structural check is added because this
  scope identifies no specific structural invariant.
- **Patterns used/created:** PAT-SPEC-001 applied; none created or changed.

### WP-2: Simplify helpers without changing behavior
- **Code-writer:** Python Developer
- **Files:** `app/repos/repo_helpers.py`, `tests/test_repo_helpers.py`,
  `tests/test_sqlite_store.py`, `tests/test_turn_store.py`.
- **Inputs:** The helper behavior tests in `tests/test_repo_helpers.py` and
  relevant existing regressions in `tests/test_sqlite_store.py` and
  `tests/test_turn_store.py` pass against the current helper module before
  implementation edits. Existing repository consumers continue to import the
  helper functions from `app.repos.repo_helpers`.
- **Outputs:** Refactor and simplify `app/repos/repo_helpers.py` while retaining
  the behavior and caller contracts captured by the focused tests. Keep changes
  confined to the listed files; do not add dependencies, compatibility
  wrappers, unrelated cleanup or a structural linter.
- **Acceptance criteria:** All characterized helper behavior remains the same,
  including observable return shapes, copy isolation, timestamp handling,
  validation boundaries/errors, SQL and parameter construction, and committed
  turn data. Existing relevant repository behavior is unchanged. The helper
  implementation is demonstrably simpler by removing redundant branching or
  duplicated work identified during review, without introducing a new
  abstraction solely to reduce line count. T-2.1 and T-2.2 pass, including the
  full focused regression command in the Test Spec.
- **Patterns used/created:** PAT-SPEC-001 applied; none created or changed.

## 4. Other Details
- **Risks:** Under-characterized edge cases could be unintentionally changed during simplification.
- **Rollback plan:** Revert only the scoped helper/test changes; retain the characterization tests that establish useful behavior.
- **Patterns applied/created:** PAT-SPEC-001 applied without status changes; none created; PAT-ARCH-002 unchanged.
- **Approvals:** No ADR or additional pattern approval is required for this scope; do not promote or modify pattern status.
- **Non-goals:** Repository architecture, SQLite ownership, caller redesign, unrelated cleanup, structural checks without a named invariant, and requirement/ADR mutation.
