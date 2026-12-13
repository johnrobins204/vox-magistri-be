---
id: SPEC-0071
requirement: REQ-0079
adr: ADR-0054
status: draft
date: 2026-12-12
---

# Bounded regression characterization

## 1. Requirement

[REQ-0079](../requirements/LOG.md#req-0079) under proposed
[ADR-0054](../adr/0054-bounded-regression-characterization.md).

- Add only regression tests in new, separate files; runtime code and active helper
  refactor artifacts remain unchanged.
- Use current revision/session terminology and real file-backed SQLite for exact
  turn-message persistence, replay, and late-phase rollback characterization.
- Keep domain cases parametrized and narrow: HP/currency/treasure/charges plus the
  action-economy and derived-stat boundaries recorded as uncovered in `mutants/mutmut.txt`.
- Use stdlib timeout fences: `asyncio.wait_for` for awaited WebSocket work and a
  terminated child process for synchronous `_runs`; add no timeout dependency.

## 2. Test Spec

Run each package with the repository venv and its named test file. A package passes
only when its focused pytest command exits 0, including a normal run and the
applicable hard deadline. No package may import or mutate
`tests/test_repo_helpers.py`.

### WP-1

| ID | What is exercised / expected observable outcome | Target |
|---|---|---|
| T-1.1 | `prepare_commit_message_bundle` with explicit final intent, receipt, nested plan/outcome/tool evidence and duplicate committed effects; exact ids, content, meta, deduplicated effects, `draft_id` and integer `revision` are returned without aliases or input mutation | `tests/test_req0079_sqlite_turn_characterization.py` |
| T-1.2 | A real file-backed commit through `SqliteTurnRepo`; exact persisted session draft lifecycle/revision, linked character, committed-turn row, two message rows and decoded receipt resolution match the bundle, while the raw session uses `created_at` and the current schema rather than legacy terminology | `tests/test_req0079_sqlite_turn_characterization.py` |
| T-1.3 | Reopening and replaying the same identity with changed payloads; no duplicate rows are inserted, original payload/receipt/message ids survive, and replay rejection for a different draft or revision leaves persisted state unchanged | `tests/test_req0079_sqlite_turn_characterization.py` |
| T-1.4 | A SQLite trigger aborts the late assistant-receipt insert; draft, character, encounter, audit, committed-turn and message state all equal the pre-commit snapshot, and a subsequent trigger-free commit succeeds | `tests/test_req0079_sqlite_turn_characterization.py` |

### WP-2

| ID | What is exercised / expected observable outcome | Target |
|---|---|---|
| T-2.1 | Parametrized `Character.grant_temp_hp`, `take_damage` and `heal` boundaries cover zero, equal, lower, overflow and invalid negative amounts; exact temporary/current HP, returned actual loss/healing and failure atomicity are observed | `tests/test_req0079_domain_boundaries.py` |
| T-2.2 | Parametrized `CurrencyPurse.spend`, `spend_cp`, `spend_gp` and `Treasure.spend_coins` cover exact denomination balances, exact total funds, zero, conversion/remainder, overdraw and negative input; success gives exact denomination state and failure preserves it | `tests/test_req0079_domain_boundaries.py` |
| T-2.3 | Parametrized `WondrousItem.expend_charge` and `restore_charges` cover untracked charges, exact depletion, insufficient count, invalid count, zero restoration and capping at `max_charges`; observable charges and restored delta are exact, with failures atomic | `tests/test_req0079_domain_boundaries.py` |
| T-2.4 | Only currently uncovered action-economy/derived-stat boundaries are exercised: `all_modifiers`, hit-die spend/recovery, persistent-resource spend/restore/state lookup, `PlanProgress.complete_next`, movement/`apply_step`, passive skill bonus, skill bonus and equipped armor-class edge composition; expected numeric values, budget transitions and typed failures are exact | `tests/test_req0079_domain_boundaries.py` |

### WP-3

| ID | What is exercised / expected observable outcome | Target |
|---|---|---|
| T-3.1 | A child process runs `_runs` against adversarial capitalized words, connector chains, lowercase separators and repeated maximal-run prefixes; it exits normally and returns the exact maximal run groups | `tests/test_req0079_world_mentions_fence.py` |
| T-3.2 | The parent joins with a short hard deadline and terminates/joins any stalled child; normal source finishes before the deadline and a nonterminating mutation fails deterministically instead of hanging pytest | `tests/test_req0079_world_mentions_fence.py` |

### WP-4

| ID | What is exercised / expected observable outcome | Target |
|---|---|---|
| T-4.1 | `_await_reply` receives a wakeable-subscription fake that never emits and a queued durable store; the inner WebSocket timeout emits the exact terminal timeout error and unsubscribes | `tests/test_req0079_ws_generation_fence.py` |
| T-4.2 | The entire stalled-await invocation is wrapped in an outer `asyncio.wait_for` hard deadline; a source-compatible run completes before it, while a mutation that stalls generation is cancelled and makes the test fail instead of hanging mutation pytest | `tests/test_req0079_ws_generation_fence.py` |

## 3. Work Packages

### WP-1: Characterize real-SQLite turn bundle and replay (implement first)

- **Code-writer:** Python Developer
- **Files:** `tests/test_req0079_sqlite_turn_characterization.py`
- **Inputs:** Proposed ADR-0054 and the current public shapes in
  `app/repos/repo_helpers.py`, `app/repos/turns.py`, `app/repos/sessions.py` and
  `app/repos/db.py`; no imports from `tests/test_repo_helpers.py` or helper-refactor
  artifacts. Use `tmp_path`, `SqliteDatabase`, `SqliteSessionRepo` and
  `SqliteTurnRepo` directly with local test fixture data.
- **Outputs:** One separate file implementing T-1.1 through T-1.4, with a local
  file-backed database fixture and raw-SQL assertions only where needed to prove
  persisted state.
- **Acceptance criteria:** Exact current message resolution and row state are
  characterized without duplicating broad helper behavior. Commit and reopen replay
  preserve identity, integer `revision`, ids, roles, metadata and original data;
  wrong draft/revision replay is rejected. The receipt-insert trigger rolls back the
  whole transaction and a retry succeeds. Tests use no compatibility aliases and no
  `sessions.character` value as the canonical character. Satisfy every item in this
  package's Test Spec subsection.
- **Patterns used/created:** PAT-ARCH-002, PAT-ARCH-022; none created.

### WP-2: Add focused domain boundary characterization

- **Code-writer:** Python Developer
- **Files:** `tests/test_req0079_domain_boundaries.py`
- **Inputs:** Current public models/functions in
  `app/models/character/character.py`, `app/models/character/progression.py`,
  `app/models/inventory/treasure.py`,
  `app/models/inventory/equipment.py`, `app/models/action_economy/`,
  `app/services/action_economy/action_economy_transitions.py` and
  `app/rules/skills.py`; mutation targets in `mutants/mutmut.txt`. Existing tests are
  comparison inputs, not imports or fixtures. Do not expand into already-covered
  spell, actor-resolution, audit or service wiring behavior.
- **Outputs:** One separate parametrized test file implementing T-2.1 through T-2.4;
  parameter ids must name the boundary and expected result or error.
- **Acceptance criteria:** Character, spending and charge cases assert exact state
  and return values, and all rejection cases prove the pre-call model remains
  unchanged. Action-economy/derived-stat cases are limited to the named uncovered
  boundaries in T-2.4; they do not recreate broader execution, resolution or
  character serialization tests. The file passes independently. Satisfy every item
  in this package's Test Spec subsection.
- **Patterns used/created:** PAT-ARCH-021; none created.

### WP-3: Bound adversarial world-mention scanning

- **Code-writer:** Python Developer
- **Files:** `tests/test_req0079_world_mentions_fence.py`
- **Inputs:** `_runs` in `app/intelligence/world_mentions.py`, stdlib
  `multiprocessing`, `Queue`, and the six timeout targets recorded in
  `mutants/mutmut.txt`. The child target and expected fixtures must be local to the
  new test file.
- **Outputs:** A spawn-safe child worker and parametrized adversarial cases covering
  T-3.1 and T-3.2, with parent timeout, termination and join cleanup.
- **Acceptance criteria:** Correct `_runs` output completes within the deadline.
  A child still alive after the fence is terminated and joined, and the test fails
  with a clear assertion rather than leaving a process or hanging pytest. No
  production code, plugin marker or global pytest timeout is added. Satisfy every
  item in this package's Test Spec subsection.
- **Patterns used/created:** none (the fence is test-local).

### WP-4: Bound stalled WebSocket reply generation

- **Code-writer:** Python Developer
- **Files:** `tests/test_req0079_ws_generation_fence.py`
- **Inputs:** `app/api/v1/ws.py`, PAT-ARCH-015, stdlib `asyncio.wait_for`, and local
  socket, subscription, inference and queued-store fakes. Do not import fixtures or
  classes from `tests/test_ws_session.py`.
- **Outputs:** One async test module implementing T-4.1 and T-4.2 with an inner
  short production timeout and a strictly longer outer `wait_for` fence.
- **Acceptance criteria:** Normal stalled generation returns a single timeout error,
  uses the queued user id, and unsubscribes. The outer fence terminates a broken
  await path and causes a deterministic test failure. No `pytest-timeout`,
  dependency, marker, runtime, or WebSocket route change is introduced. Satisfy
  every item in this package's Test Spec subsection.
- **Patterns used/created:** PAT-ARCH-015; none created.

## 4. Other Details (at most ten lines)

- **Risks:** Overly broad assertions may duplicate existing suites; process and clock
  deadlines must allow slow local CI without hiding true stalls.
- **Rollback plan:** Delete the four named REQ-0079 test files; no production,
  dependency, schema or configuration rollback is needed.
- **Patterns applied/created:** PAT-ARCH-002, PAT-ARCH-015, PAT-ARCH-021 and
  PAT-ARCH-022 as accepted/proposed; no pattern created or changed.
- **Non-goals:** No runtime fix, helper refactor, backlog/audit/spec-0070 edit,
  `pytest-timeout` dependency, broad mutation cleanup or cross-platform process
  framework.
