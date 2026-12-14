---
id: ADR-0061
status: accepted
date: 2026-12-14
requirement: REQ-0089
supersedes: null
superseded_by: null
---

# Keep reference-ingest implementation under scripts/ingestion

## Context

`scripts/ingest_open5e.py` is the maintained 947-line offline generator. It reads
gitignored `dnd_data/`, writes committed `app/reference/*.json`, and contains a
module CLI (`python -m scripts.ingest_open5e`). The human has accepted
`scripts/ingestion/` as the implementation boundary.

PAT-ARCH-006 keeps committed reference files runtime-canonical. PAT-ARCH-007 keeps
upstream sync, allowlist/projection/normalization, budgets and attribution as
build-time concerns. Neither pattern requires an internal import surface at the
old script path. No maintained launcher, README command, CI job or test calls the
old module as an external CLI; current executable references are the script's own
docstring and completed historical specs, while active tests import the file as
Python implementation.

**ADR triggers**

| Trigger | Result | Reason |
|---|---|---|
| Two or more viable approaches | Fired | The accepted package can either become the sole CLI module or retain the old path as a thin CLI launcher. |
| Cross-cutting convention | Fired | The choice fixes the build-tool/runtime package boundary and the supported ingestion command. |
| Hard to reverse | Not fired | The move is a git rename plus path updates; runtime data and APIs do not change. |
| New dependency/external service | Not fired | No dependency or network behavior is added. |
| Accepted-pattern deviation | Not fired | PAT-ARCH-006/007 retain the existing data and ingest semantics. |

## Decision Drivers

Weights use 3 (high), 2 (medium), 1 (low). Scores use 1 (poor) to 5 (strong).

| Dimension | Weight | Why it matters here |
|---|---|---|
| Simplicity / smallest-edit fit | 3 | Relocate the existing implementation without redesign or a second orchestration surface. |
| Reversibility | 3 | Keep the change undoable as a file move and command-path update. |
| Maintainability for one part-time person | 3 | One canonical implementation and CLI path are easier to inspect and test. |
| Reuse of existing patterns/dependencies | 2 | Preserve PAT-ARCH-006/007 and the existing offline toolchain. |
| Fun / learning value | 2 | A clear package boundary is useful without speculative infrastructure. |
| Performance / scalability | 1 | Ingestion is on demand and off the request path. |
| Security hardening beyond sane defaults | 1 | Avoid accidental runtime or upstream transport coupling; no production hardening is in scope. |
| Build/runtime separation (added) | 3 | Implementation must be under repository scripts, not the FastAPI runtime package. |
| CLI continuity (added) | 2 | Retaining the old command is valuable only if it is an actual external workflow, not merely an internal import path. |

## Considered Options

1. **Canonical package and command:** move implementation to
   `scripts/ingestion/open5e.py`, delete `scripts/ingest_open5e.py`, and support
   `python -m scripts.ingestion.open5e`.
2. **Canonical package plus legacy CLI launcher:** move implementation to
   `scripts/ingestion/open5e.py`, but retain `scripts/ingest_open5e.py` as a
   CLI-only delegator with no re-exports or implementation.
3. **Status quo:** leave implementation in `scripts/ingest_open5e.py`.

## Rubric Scoring

| Option | Simplicity | Reversibility | Maintainability | Reuse | Fun | Performance | Security | Separation | CLI continuity | Total |
|---|---|---|---|---|---|---|---|---|---|---|
| 1. Canonical package and command | 5: one move, no launcher | 5: one isolated git move and path update | 5: one implementation and one command own the workflow | 4: existing code and tooling remain, with path updates | 3: clarifies a practical package boundary | 5: unchanged offline workload | 5: no extra import or transport surface | 5: implementation is wholly under `scripts/` and outside `app/` | 2: old command deliberately changes | **88** |
| 2. Package plus legacy launcher | 4: one small extra file remains | 4: two paths must be kept aligned during rollback | 3: the launcher can drift or be mistaken for implementation | 4: preserves the existing command but adds delegation | 3: demonstrates CLI composition | 5: launcher overhead is irrelevant | 5: no re-export is allowed and implementation stays offline | 4: the wrapper is under `scripts/`, but two entry surfaces exist | 5: preserves the documented old command | **79** |
| 3. Status quo | 5: no move | 5: no change | 2: current flat location works but leaves the required package absent | 5: all current paths work | 1: no boundary clarification | 5: unchanged | 5: already offline | 1: fails the accepted `scripts/ingestion/` requirement | 5: preserves the old command | **71, disqualified** (fails requirement) |

## Decision Outcome

Choose **Option 1**, the canonical package and command, with a weighted total of
88/100. Move the implementation without semantic redesign to
`scripts/ingestion/open5e.py`; its supported CLI entry point becomes
`python -m scripts.ingestion.open5e`. Delete `scripts/ingest_open5e.py`.

The old file is not retained as an external CLI orchestration boundary: repository
evidence shows no maintained command invoking it outside the implementation's own
docstring and historical, completed specs, and tests use it as internal Python
implementation. On this pre-launch project that does not justify a compatibility
launcher or alias. The trade-off is an intentional command-path change.

## Consequences

- Positive: one canonical implementation, one CLI entry point, and no duplicate
  or compatibility import path.
- Positive: `app/reference/*.json` stays runtime-canonical; runtime imports and
  PAT-ARCH-006/007 ingestion behavior remain unchanged.
- Negative: active tooling, direct test imports, usage messages and attribution
  wording must name `scripts.ingestion.open5e`.
- Implementation scope: move the module; add only required package markers;
  recalculate repository paths for the new depth; update direct tests and
  maintained tooling scopes; retain `scripts/sync_open5e.py`, `dnd_data/`,
  overlays, licenses and all generator rules; do not regenerate dataset JSON.
- Guardrail: `scripts/ingest_open5e.py` must be absent. No re-export, wrapper,
  sys-path alias, or compatibility import may be introduced. Structural checks
  must keep `app/` from importing ingestion code and keep the generator free of
  HTTP/upstream-host dependencies.

## Pattern Impact

Uses accepted PAT-ARCH-006 and PAT-ARCH-007 without amendment or supersession.
No pattern is created or changed.
