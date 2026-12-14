---
id: ADR-0062
status: accepted
date: 2026-12-14
requirement: REQ-0091
supersedes: null
superseded_by: null
---

# Keep the Open5e entrypoint thin behind focused ingestion modules

## Context

ADR-0061 and REQ-0089 establish `scripts/ingestion/open5e.py` as the canonical
CLI for the staged move from `scripts/ingest_open5e.py`. REQ-0091 is a follow-up,
not a second package move: the current worktree already contains the moved
947-line module, the old module is absent, and the work from REQ-0089 remains
`in_progress`. Other staged or unstaged work must be treated as concurrent state;
this decision does not authorize resetting, rebasing, or rewriting it.

The moved module currently combines domain transforms, shared id/overlay logic,
configuration, file I/O, attribution, measurement, and CLI dispatch. PAT-ARCH-006
and PAT-ARCH-007 define the output and build-time guarantees but do not prescribe
the internal module topology. ADR-0061 deliberately made only the package move
and prohibits compatibility aliases.

## Decision Drivers

Weights use 3 (high), 2 (medium), 1 (low). Scores use 1 (poor) to 5 (strong).

| Dimension | Weight | Why it matters |
|---|---:|---|
| Simplicity / smallest edit | 3 | This is a refactor inside one newly moved tool. |
| Reversibility | 3 | The decomposition should remain a set of reviewable moves. |
| Maintainability | 3 | The file currently mixes unrelated dataset, I/O and CLI concerns. |
| Existing patterns/dependencies | 2 | Preserve PAT-ARCH-006/007 and the stdlib-only toolchain. |
| Fun / learning value | 2 | Clear domain examples are useful without a framework. |
| Performance/scalability | 1 | Work is on demand and off the request path. |
| Security beyond defaults | 1 | The existing offline build boundary is the relevant guard. |
| Entrypoint/domain boundary | 3 | `open5e.py` must dispatch but contain no transforms. |
| Behavior/byte preservation | 3 | Existing JSON and tests are the characterization baseline. |
| Staged-migration containment | 3 | Work must extend REQ-0089 without duplicating its move or disturbing concurrent files. |

## Considered Options

1. **Focused concerns and domains:** separate `weapons.py`, `creatures.py` and
   `classes.py`; put cohesive rules/conditions handling in a domain module; and
   extract `core.py`, `config.py`, `io.py` and `attribution.py`. Keep only CLI
   parsing and dispatch in `open5e.py`.
2. **Vertical domain modules with one support module:** keep each domain transform
   and its ingest workflow together, but combine generic config, I/O and
   attribution support in one shared `support.py`; keep `open5e.py` as CLI/dispatch.
3. **Thin facade plus incremental helpers:** retain the current transform and
   orchestration internals in `open5e.py`, adding only a few helper modules when
   convenient.

## Rubric Scoring

| Option | Simplicity | Reversibility | Maintain. | Reuse | Fun | Perf. | Security | Boundary | Bytes/tests | Staged fit | Total |
|---|---|---|---|---|---|---|---|---|---|---|---:|
| 1. Focused concerns/domains | 4: mechanical moves into named concerns | 4: each domain is isolated | 5: ownership follows the current distinct transform blocks | 5: reuses PAT-006/007 and stdlib | 3: practical package design | 5: same Python workload | 5: network remains owned by sync script | 5: directly satisfies thin entrypoint and domain modules | 5: existing tests and byte diffs characterize every move | 4: lands atop the moved path but touches several files | **107/120** |
| 2. Vertical domains + support | 5: fewer files and indirection points | 5: mostly whole domain moves | 3: unrelated support concerns share one module | 4: preserves current dependencies and patterns | 4: compact package shape | 5: unchanged | 5: offline boundary remains | 4: domains are clear, but one support module is broad | 4: fewer moves, though support coupling affects all datasets | 3: still expands beyond REQ-0089 and needs coordinated tests | **98/120** |
| 3. Facade + incremental helpers | 2: leaves most of the 947-line module to manage | 5: little changes at once | 2: CLI, domains and shared logic remain coupled | 5: no dependency or pattern change | 1: no meaningful new boundary | 5: unchanged | 5: unchanged | 1: fails the no-domain-transforms requirement | 5: smallest semantic risk | 4: easiest to place on the staged move | **79/120, disqualified** |

## Decision Outcome

Choose **Option 1**, **107/120**. It satisfies the follow-up's required topology
while keeping the already accepted command and build-time boundary from
ADR-0061. The trade-off is a wider file move and test-import update than Option 2;
the cost is justified by making domain transforms, shared policy and side effects
independently inspectable.

`open5e.py` will own argument parsing, usage errors, and dispatch only. Domain
modules will own weapons, creatures, classes, and cohesive rules/conditions
transforms. Shared modules will own cross-dataset normalization/id/overlay policy,
constants and paths, file operations, and attribution respectively. No domain
module will import runtime `app` services; no ingestion module will own upstream
network access.

## Consequences

- Positive: one clear owner for each transform and for shared I/O/policy.
- Positive: PAT-ARCH-006 and PAT-ARCH-007 behavior, ADR-0061's command, and
  generated catalog bytes remain unchanged.
- Negative: active tests must import the new owning modules instead of reaching
  into `open5e.py`; implementation will be more files.
- Follow-up: inventory and preserve the staged REQ-0089 diff before editing; do
  not reset unrelated changes. Move behavior first under characterization,
  verify the JSON datasets and attribution by exact bytes, then add structural
  guards for the CLI-only rule and domain ownership.
- Follow-up: do not add wrappers, re-exports, aliases, delegators, `sys.path` or
  `sys.modules` compatibility surfaces. A duplicate callable in `open5e.py` is
  also prohibited.

## Pattern Impact

Uses accepted PAT-ARCH-006 and PAT-ARCH-007 without amendment. ADR-0061 remains
accepted and in force; this ADR refines the implementation topology only after its
package-boundary decision. No accepted pattern is changed and no new pattern is
created.
