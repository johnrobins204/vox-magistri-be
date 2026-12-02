---
id: ADR-0023
status: accepted
date: 2026-12-02
requirement: REQ-0040
supersedes: null
superseded_by: null
---

# Make the JSON backlog canonical and generate the requirements log

## Context

The workflow already stores each requirement twice: `.github/BACKLOG.json`
contains structured state, tasks and follow-ups, while
`docs/requirements/LOG.md` contains the normative restatement and links.
`scripts/backlog.py` is the only intended editor, but currently writes both
files, and `tests/test_backlog_schema.py` enforces only that LOG ids are a
subset of backlog ids. The repository has 39 JSON items and 31 LOG rows.
That observed divergence makes the two-writer model a maintenance problem;
the files are not large enough to justify a database.

Applicable guidance is `docs/constraints.md`: smallest edit, solo part-time
maintenance, reversibility, and no production scale assumption. No pattern
defines the backlog format. This decision preserves the intended coworking
interface around `scripts/backlog.py`.

## Decision Drivers

Weights use High = 3, Medium = 2, Low = 1. Scores use 1–5.

| Dimension | Weight | Why it matters here |
|---|---:|---|
| Simplicity / smallest-edit fit | 3 | The repository already has JSON and one deterministic CLI. |
| Reversibility | 3 | Workflow changes must be easy to recover from in git. |
| One-person maintainability | 3 | One part-time maintainer already must update all agent instructions. |
| Reuse of existing tooling | 2 | `json`, `pathlib`, tests and `scripts/backlog.py` are already present. |
| Coworking-agent compatibility | 3 | Agents are explicitly instructed to use the CLI, never inspect or hand-edit aggregate files. |
| Readability and history | 2 | Human review and git blame should remain useful. |
| Merge / concurrent-agent behavior | 2 | Parallel or overlapping agent sessions can edit different requirements sequentially, and git text merges should remain possible. |
| Migration complexity | 3 | A format change should not require a data service or broad rewrite. |
| Fun / learning value | 2 | The charter treats useful tooling learning as legitimate. |
| Performance / scalability | 1 | Current data is tens, not millions, of records; scale is explicitly not a project goal. |
| Security beyond sane defaults | 1 | No backlog secrets or runtime exposure are introduced by any option. |

## Considered Options

1. Current dual-write Markdown plus JSON.
2. Existing JSON as canonical data with `LOG.md` generated read-only.
3. SQLite as canonical storage with a CLI and generated Markdown export.
4. Hybrid per-requirement files plus a generated aggregate index.

## Rubric Scoring

Each cell gives the score and repository-grounded reason.

| Option | Simple | Reversible | Maintain | Reuse | Agents | Read/history | Merge | Migration | Fun | Perf | Security | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---:|
| 1 Current dual-write | 4: already implemented in `backlog.py` | 5: plain text | 2: two writes have drifted to 39/31 | 5: existing script/tests | 5: current documented interface | 3: readable, but duplicate git history | 2: same two aggregate files collide | 5: no work | 2: no new learning | 3: sufficient today, aggregates grow | 5: no runtime surface | **95** |
| **2 Canonical JSON + generated LOG** | **4: generator and assertions are localized** | **5: text remains git-reversible** | **5: one source eliminates dual-write drift** | **5: stdlib JSON and current schema/tests** | **5: same CLI commands; internals change only** | **4: LOG stays reviewable; JSON diff is structured** | **3: one canonical aggregate still collides, LOG need not be merged by hand** | **4: one-time import from existing fields plus restatements** | **3: deterministic generation without a new stack** | **4: filtering by 40 JSON items is trivial** | **5: no new trust boundary** | **108** |
| 3 SQLite canonical | 2: schema, transactions and export are new | 2: binary rollback is less inspectable | 2: schema and CLI maintenance added | 3: `sqlite3` exists, but workflow tests do not | 1: all agent/docs assumptions about JSON change | 1: binary history hides row-level review | 1: git cannot merge database rows | 2: export/import and schema required | 4: database design has learning value | 5: indexed queries | 4: still local, but harder to inspect | **56** |
| 4 Per-requirement files + generated index | 2: new directory format, loader, generator and migration | 4: text remains recoverable | 4: small records, but more files and migration rules | 3: JSON/Markdown are reused, orchestrator is new | 2: script can hide it, but docs/tests must be rewritten | 5: focused diffs, blame and conflict-free record files | 5: unrelated requirements become separate files | 2: split 39 records and preserve IDs | 4: modular tooling | 3: directory scans are trivial | 5: no new trust boundary | **84** |

## Decision Outcome

Choose Option 2. It is the highest-scoring option and directly addresses the
owner's discomfort: the growing Markdown file is no longer maintained; it is a
read-only generated view. `.github/BACKLOG.json` remains the canonical
structured record, reusing the CLI and all current agent commands. The trade-off
is that it remains one canonical aggregate JSON file, so simultaneous edits to
that same file are not linearly scalable. At this repository's 39-item,
solo-agent scale, the lower migration cost and unchanged coworking contract
outweigh that speculative concern. Option 4 is the fallback if multiple human
contributors or frequent overlapping branches make aggregate-file conflicts
real and recurring.

Required follow-up:

1. Move the normative restatement into the canonical JSON item schema.
2. Make `scripts/backlog.py` regenerate `LOG.md`; `add` and `set` must never
   patch Markdown rows directly.
3. Generate the complete LOG from JSON and mark it as generated.
4. Add a byte-for-byte idempotent-generation test, a round-trip test for all
   LOG columns, and a drift test requiring every JSON item to have a generated
   row.
5. Update the workflow prose so agents still use only `scripts/backlog.py`.

Likely files are `scripts/backlog.py`, `.github/BACKLOG.json`,
`docs/requirements/LOG.md`, `docs/requirements/README.md`,
`tests/test_backlog_cli.py`, `tests/test_backlog_schema.py`,
`.github/copilot-instructions.md`, `.github/agents/coworking.agent.md`,
`.github/agents/spec-writer.agent.md`,
`.github/agents/session-cleanup.agent.md`, and
`.github/instructions/tests.instructions.md`.

## Consequences

- Positive: one source of truth, no manual LOG maintenance, better drift checks,
  preserved human-readable review and existing CLI compatibility.
- Negative: generated LOG and JSON still grow as aggregate files; JSON merges
  retain the current limitations.
- Follow-up work or risks accepted: Option 4 remains available if measured
  concurrent-edit conflicts justify a record-per-file migration.

## Pattern Impact

No new pattern is needed. No accepted pattern is changed or superseded; this is
a repository workflow convention implemented through the existing backlog CLI.
