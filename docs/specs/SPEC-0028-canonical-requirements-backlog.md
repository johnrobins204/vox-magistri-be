---
id: SPEC-0028
requirement: REQ-0040
adr: ADR-0023
status: draft
date: 2026-12-02
---

# Make the JSON backlog canonical and generate the requirements log

## 1. Requirement

REQ-0040; restatement in
[`docs/requirements/LOG.md`](../requirements/LOG.md) (row REQ-0040). ADR:
[ADR-0023](../adr/0023-requirements-backlog-storage.md) (status **accepted**).

- `.github/BACKLOG.json` is the only canonical requirements store; each item
  carries its normative restatement and `docs/requirements/LOG.md` is a
  deterministic, read-only generated view.
- Migration preserves existing normative restatement wording and generates one
  complete row per backlog item, including backfilled REQ-0007, REQ-0009, and
  REQ-0011 through REQ-0017.
- `scripts/backlog.py` gains additive full-log synchronization and drift checking;
  existing commands, arguments, validation, return codes, and successful output
  remain compatible.
- Tests are changed first, and implementation is limited to the named workflow
  data, script, tests, and guidance; runtime code, dependencies, CI, ADRs, and
  patterns are unchanged.
- Existing staged and unstaged work is preserved: do not reset, restore, stage,
  commit, or rewrite unrelated changes; run the targeted backlog tests before the
  full gate.

## 2. Test Spec

Use temporary copies of both aggregate files for mutating CLI tests; only schema,
generated-file drift, and documentation checks read repository files directly.
For each package, inspect `git status --short` and relevant diffs before editing,
write or update that package's tests first and observe the new assertion fail, then
make the smallest implementation edit. Do not reset, restore, stage, or commit.
Run targeted tests with
`./venv-dnd-server/bin/python -m pytest -q tests/test_backlog_cli.py tests/test_backlog_schema.py`;
after all packages pass, run `scripts/gate.sh`.

### WP-1

| ID | Exercises | Expected observable outcome | Target file |
|---|---|---|---|
| T1.1 | Canonical item schema and migration | Every backlog item has a non-empty, one-line normative restatement in canonical JSON; IDs remain unique and ordered. Existing logged restatement wording is unchanged, and REQ-0007, REQ-0009, and REQ-0011–REQ-0017 now have RFC 2119 restatements. | `tests/test_backlog_schema.py`; `.github/BACKLOG.json` |
| T1.2 | Complete six-column rendering | Parsing the generated table round-trips ID, date, restatement, ADR, spec, and status to the canonical item values and existing status mapping. Every JSON item appears exactly once in numeric ID order and no noncanonical row exists. | `tests/test_backlog_schema.py`; `docs/requirements/LOG.md` |
| T1.3 | Deterministic repository artifact | Rendering the same canonical data twice is byte-identical; the checked-in LOG equals those bytes, has an explicit generated/read-only notice, and a second synchronization makes no byte change. | `tests/test_backlog_cli.py`; `docs/requirements/LOG.md` |
| T1.4 | Additive synchronization command | `sync` rewrites a stale temporary LOG as the complete canonical rendering and reports success; `sync --check` returns success without writing when current, and returns a nonzero error without writing when stale. | `tests/test_backlog_cli.py`; `scripts/backlog.py` |
| T1.5 | Malformed canonical rendering input | Missing/empty restatements, duplicate IDs, or values that cannot form an unambiguous one-line Markdown row fail with a terse `BacklogError` rather than emitting a partial LOG. | `tests/test_backlog_cli.py`; `scripts/backlog.py` |

### WP-2

| ID | Exercises | Expected observable outcome | Target file |
|---|---|---|---|
| T2.1 | Existing `add` contract | Direct and parsed `add` calls retain their arguments and returned/printed REQ ID, create the same default item state and tasks, store the supplied normalized restatement in JSON, and regenerate the complete LOG with exactly one new row. | `tests/test_backlog_cli.py`; `scripts/backlog.py` |
| T2.2 | Existing `set` contract | `set` retains its arguments, validation and `ok` output; changing status, ADR, or spec updates JSON first and regenerates the complete LOG so all corresponding cells reflect canonical data. | `tests/test_backlog_cli.py`; `scripts/backlog.py` |
| T2.3 | Existing read/task/follow-up compatibility | `next-id`, `list`, `show`, `task`, `add-task`, and `followup` retain their parser shapes, successful text output, error behavior, and JSON effects; `show` does not unexpectedly print the potentially large restatement. | `tests/test_backlog_cli.py`; `scripts/backlog.py` |
| T2.4 | Canonical behavior despite LOG drift | `next-id` depends only on JSON, while successful `add` and `set` replace stale or incomplete temporary LOG content with a full rendering; no command patches an individual Markdown row. | `tests/test_backlog_cli.py`; `scripts/backlog.py` |
| T2.5 | Validation failure safety | Duplicate IDs, unsupported statuses, missing spec paths, and ambiguous task matches preserve the existing error text/exit behavior and do not modify either temporary aggregate file. | `tests/test_backlog_cli.py`; `scripts/backlog.py` |

### WP-3

| ID | Exercises | Expected observable outcome | Target file |
|---|---|---|---|
| T3.1 | Human requirements guidance | The requirements README identifies BACKLOG JSON as canonical, LOG as generated/read-only, and `scripts/backlog.py sync` plus `sync --check` as the generation/drift interface; it does not instruct manual LOG editing. | `tests/test_backlog_schema.py`; `docs/requirements/README.md` |
| T3.2 | Agent workflow guidance | Every named repository/agent instruction consistently directs requirement mutations through `scripts/backlog.py`, describes JSON as canonical and LOG as generated, and retains each agent's existing command responsibilities and no-manual-edit guard. | `tests/test_backlog_schema.py`; `.github/copilot-instructions.md`; `.github/agents/coworking.agent.md`; `.github/agents/spec-writer.agent.md`; `.github/agents/session-cleanup.agent.md`; `.github/instructions/tests.instructions.md` |
| T3.3 | Minimal documentation diff | Review of each guidance diff shows only canonical-storage, generation/check, and directly obsolete dual-write wording changed; unrelated architecture, role, test, staging, and handoff instructions remain. | `docs/requirements/README.md`; `.github/copilot-instructions.md`; `.github/agents/coworking.agent.md`; `.github/agents/spec-writer.agent.md`; `.github/agents/session-cleanup.agent.md`; `.github/instructions/tests.instructions.md` |

## 3. Work Packages

### WP-1: Migrate canonical restatements and add deterministic full-log synchronization

- **Files:** `tests/test_backlog_cli.py`, `tests/test_backlog_schema.py`,
  `scripts/backlog.py`, `.github/BACKLOG.json`,
  `docs/requirements/LOG.md`.
- **Inputs:** The repository starts with 40 ordered JSON items and a 31-row
  Markdown log. JSON already owns each item's ID, creation date, state, ADR link,
  spec path, tasks, and follow-ups but lacks the normative restatement. The current
  LOG supplies the existing restatement wording. The absent rows are exactly
  REQ-0007, REQ-0009, and REQ-0011 through REQ-0017; their titles, tasks, and
  follow-ups in JSON are the bounded source for concise RFC 2119 backfills.
  `completed` continues to render through the existing `LOG_STATUS` mapping.
- **Outputs:** First add T1.1–T1.5 and observe the relevant failures. Add a
  required canonical restatement field to every item without altering unrelated
  item state, tasks, follow-ups, dates, links, or order. Preserve every existing
  normative restatement verbatim and author one-line, scope-preserving RFC 2119
  restatements only for the nine missing IDs. Replace row-patching helpers with
  one deterministic renderer for the generated notice, fixed table header, and
  all canonical rows in numeric ID order. Rendering must validate the complete
  input before one UTF-8 write. Add an argparse `sync` subcommand: default mode
  writes the complete rendering and prints `ok`; `--check` performs a byte
  comparison without writing, prints `ok` when current, and otherwise raises a
  terse drift error handled by the existing exit-1 path. Regenerate and check in
  the complete LOG.
- **Acceptance criteria:** T1.1–T1.5 pass. JSON alone contains all data needed to
  produce the LOG; generated output never depends on existing LOG rows. The LOG
  has one row for each of the 40 canonical items, no existing restatement wording
  is lost or paraphrased, synchronization is byte-idempotent, and a failed
  validation cannot leave a partially written generated file. Existing WIP in
  these files is incorporated rather than overwritten; no git staging/reset/
  restore/commit command is run.
- **Patterns used/created:** none; the pattern index has no applicable spec or
  code pattern for this repository workflow.

### WP-2: Route existing backlog mutations through full generation without API drift

- **Files:** `tests/test_backlog_cli.py`, `scripts/backlog.py`,
  `.github/BACKLOG.json`, `docs/requirements/LOG.md`.
- **Inputs:** Every canonical JSON item has a non-empty one-line `restatement`;
  `scripts/backlog.py` can validate and render the complete generated LOG; the
  additive `sync [--check]` command has the behavior stated in this package's Test
  Spec context. Existing public commands are `next-id`, `list`, `show`, `add`,
  `set`, `task`, `add-task`, and `followup`; downstream agents rely on their
  current arguments, terse stdout/stderr, and exit codes.
- **Outputs:** First add T2.1–T2.5 and observe the relevant failures. Make
  `next-id` consult canonical JSON only. Make `add` normalize and save its required
  `--restatement` in the new item, then invoke full rendering instead of appending
  a row. Make `set` retain all current validation, save canonical fields, then
  invoke full rendering instead of parsing or patching a row. Preserve the public
  behavior and output of all pre-existing commands, including default tasks,
  status vocabulary/mapping, spec-path validation, task matching, and the compact
  `show` format. Keep task and follow-up mutations JSON-only because they do not
  supply LOG columns. Update the checked aggregate files only if package tests
  require canonical synchronization.
- **Acceptance criteria:** T2.1–T2.5 pass. All existing CLI invocations remain
  valid and emit their prior successful output; failures do not mutate either
  file. A successful `add` or `set` leaves the entire generated LOG byte-equal to
  canonical rendering even if its starting contents drifted. No function uses LOG
  contents to allocate IDs or patch a row. Existing WIP is preserved and no git
  staging/reset/restore/commit command is run.
- **Patterns used/created:** none.

### WP-3: Document the canonical generated-log workflow for humans and agents

- **Files:** `tests/test_backlog_schema.py`, `docs/requirements/README.md`,
  `.github/copilot-instructions.md`, `.github/agents/coworking.agent.md`,
  `.github/agents/spec-writer.agent.md`,
  `.github/agents/session-cleanup.agent.md`,
  `.github/instructions/tests.instructions.md`.
- **Inputs:** `.github/BACKLOG.json` is the sole canonical requirements source;
  `docs/requirements/LOG.md` is a checked-in generated, read-only view.
  `scripts/backlog.py` retains all former commands and adds `sync [--check]`;
  `add` and `set` regenerate the full LOG. Humans and agents must mutate
  requirements only through the CLI, and spec links may continue to point to the
  generated LOG. Existing agent role boundaries, handoffs, allowed tools, staging
  policy, and gate commands remain authoritative.
- **Outputs:** First add T3.1–T3.2 and observe the relevant documentation check
  fail. Update the requirements README with the source-of-truth, generated-file,
  synchronization, and drift-check workflow. Apply only the corresponding wording
  corrections to the five named instruction files: remove dual-write/manual-LOG
  implications, retain the prohibition on direct aggregate-file edits, and keep
  existing command and role workflows compatible. Do not rewrite unrelated prose
  for style. Record the targeted backlog tests and full `scripts/gate.sh` order
  where test guidance describes verification.
- **Acceptance criteria:** T3.1–T3.3 pass. All six guidance documents agree on
  canonical storage, read-only generation, CLI-only mutation, and checking drift;
  coworking, spec, and cleanup flows retain their previous responsibilities and
  command compatibility. Diffs contain no unrelated instruction changes, existing
  WIP is preserved, and no git staging/reset/restore/commit command is run.
- **Patterns used/created:** none.

## 4. Other Details (at most ten lines)

- **Risks:** A bad migration could silently alter historical restatements; generated aggregate writes can conflict with unrelated WIP.
- **Rollback plan:** Revert only this spec's script/data/test/guidance edits and regenerate the former checked LOG; no runtime or database migration exists.
- **Patterns applied/created:** none; the index has no applicable spec/code pattern and ADR-0023 says no pattern changes.
- **Non-goals:** `app/`, `frontend/`, dependencies, CI, patterns, ADRs, runtime behavior, git staging/reset/commit, and unrelated cleanup or WIP.
- **Gate order:** targeted `tests/test_backlog_cli.py tests/test_backlog_schema.py`, then `scripts/gate.sh`; do not commit.
