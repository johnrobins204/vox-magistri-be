---
id: ADR-0054
status: proposed
date: 2026-12-12
requirement: REQ-0079
supersedes: null
superseded_by: null
---

# Use stdlib bounded fences for focused characterization tests

## Context

REQ-0079 adds regression evidence, not runtime behavior. Existing accepted
PAT-ARCH-002, PAT-ARCH-015 and PAT-ARCH-022 own the SQLite, streaming and revision
turn boundaries; PAT-ARCH-021 also bounds the uncovered mechanics. Current tests
already cover broad turn persistence, but `prepare_commit_message_bundle` is
characterized mainly in actively edited `tests/test_repo_helpers.py`.
`mutants/mutmut.txt` additionally records WebSocket and `_runs` timeouts, plus
uncovered or surviving damage, currency, charge and action-economy boundaries.

New tests must be separate files. They must assert the current session shape
(`created_at` only), draft revision terminology, exact commit messages and durable
replay, without changing active helper-refactor artifacts.

## Decision Drivers

| Dimension | Weight | Why it matters here |
|---|---:|---|
| Simplicity / smallest-edit fit | 15 | Test-only work should avoid production or suite-wide infrastructure changes. |
| Reversibility | 15 | A first coverage pass should be removable without changing runtime shape. |
| Maintainability for one maintainer | 15 | Timeout mechanics must be understandable beside the two tests that need them. |
| Reuse of existing stack/dependencies | 10 | Python stdlib and existing pytest are available; `pytest-timeout` is not in `requirements-dev.in`. |
| Fun / learning value | 5 | Focused mutation-driven boundary discovery is useful, but infrastructure is not the goal. |
| Performance / scalability | 3 | Mutation runs need bounded, low-overhead tests, not production-scale isolation. |
| Hard-fence completeness | 30 | Both an awaited stall and a synchronous scanner loop must terminate deterministically. |
| Collision isolation | 7 | Active helper/spec/audit files and `tests/test_repo_helpers.py` must remain untouched. |

## Considered Options

1. Separate tests with stdlib fences: real SQLite characterization, `asyncio.wait_for`
   for async WebSocket generation, and a child process for synchronous `_runs`.
2. Add `pytest-timeout` and apply test markers/time limits globally or to the new tests.
3. Keep existing pytest behavior and add assertions without outer hard fences.

## Rubric Scoring

Scores are 1-5; weighted total is the sum of `weight × score / 5`.

| Option | Simplicity | Reversibility | Maintainability | Existing stack | Fun | Performance | Hard fence | Collision isolation | Weighted total |
|---|---|---|---|---|---|---|---|---|---:|
| 1. stdlib fences | 4 — two focused fence styles | 5 — no dependency or runtime change | 4 — fences remain beside affected tests | 5 — stdlib + installed pytest/asyncio | 4 — directly exercises real boundaries | 3 — one short scanner child process | 5 — wait and process APIs cover await and CPU-loop stalls | 5 — distinct REQ-0079 test files avoid active edits | **91.8** |
| 2. pytest-timeout | 5 — marker-based setup | 4 — removing one dev dependency is straightforward | 5 — one test convention for sync and async | 2 — absent from `requirements-dev.in` and its lock file | 3 — plugin setup is secondary to the behavior | 4 — plugin setup is lighter per test | 5 — an outer test timeout can interrupt blocking sync code | 5 — can also live in separate files | **88.4** |
| 3. no outer fence | 5 — assertions only | 5 — no infrastructure change | 1 — recorded WebSocket/`_runs` timeouts remain | 5 — uses no addition | 1 — stalls hide mutation findings | 5 — no fence overhead | 1 — cannot terminate `await Future()` or a looping `_runs` mutation | 3 — separate files possible but characterization remains exposed to hangs | **57.2** |

## Decision Outcome

Choose option 1. It narrowly wins because it fully bounds both failure modes without
adding a dependency, changing runtime code, or widening test configuration. The tradeoff
is maintaining two test-local mechanisms: an awaitable outer deadline for the
WebSocket coroutine, and process termination for `_runs`, whose CPU loop cannot be
interrupted reliably by `asyncio.wait_for`.

Implementation uses new files only:

- one real-SQLite commit characterization file for exact rows, `revision` replay
  identity, current `created_at`-only session fields, and one late receipt-insert
  failure proving whole-transaction rollback;
- one focused parametrized domain-boundary file, limited to Character HP, purse and
  treasure spending, WondrousItem charges, and the surviving action/derived-stat
  boundaries identified in `mutants/mutmut.txt`;
- one bounded scanner file and one bounded WebSocket-generation test file.

SQLite exact-state work targets the `SqliteDatabase` transaction and public turn/repo
surface, not helper duplication. The rollback test intentionally covers only the late
message phase because `tests/test_repos_turns_world.py` already parametrizes all
material phases. Existing broad tests remain unchanged.

## Consequences

- Positive: mutation runs terminate on the two known stall classes; no new dependency.
- Positive: exact persisted state and replay are characterized against actual SQLite.
- Negative: `_runs` coverage requires short-lived child-process plumbing.
- Risk accepted: platform process behavior is sufficient for this local Linux hobby
  repository; no cross-platform production test infrastructure is in scope.

## Pattern Impact

No pattern change is required. Uses PAT-ARCH-002, PAT-ARCH-015, PAT-ARCH-021 and
PAT-ARCH-022 without deviation or mutation. No accepted pattern is changed.
