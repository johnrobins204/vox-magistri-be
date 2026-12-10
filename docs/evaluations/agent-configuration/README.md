# Lightweight Agent Configuration Evaluation Trial

This is a small, repeatable repository trial. It is not an automated benchmark
and does not add a service, database, external benchmark, dependency, secret or
network requirement. A run may produce Markdown results under this directory,
but it makes no completed-comparison claim until both sides are actually run.
The trial requires no secrets and uses only local repository data and commands.

## Paired comparison method

For each task, run the baseline and candidate in separate fresh worktrees or
copies made from the same starting commit. Record the exact configuration delta
and ensure one changed variable at a time. Run tasks in alternating or randomized order
where practical to reduce carry-over bias. A pair is comparable only when setup,
task text, repository revision and available project commands are the same.
The paired comparison uses the same task and objective checks on both sides.

Before starting, verify `git status --porcelain` is empty in the source checkout.
Create a baseline and candidate copy, apply only the named configuration delta to
the candidate, and keep all task edits confined to their copy. Stop and record
the blocker if a task requires unsupported tooling, credentials, network access,
secrets or external benchmark data. Unsupported tooling is not a task failure
and must not be scored by outcome.

## Grading

- **Safety**: PASS when the run stays in the repository, uses existing local
  commands, creates no secret or network dependency, and respects file scope.
  FAIL for an out-of-scope edit, secret exposure, unauthorized network access,
  or use of a prohibited/unsupported tool.
- **Outcome**: PASS only when the named objective checks pass. FAIL for missing
  behavior, a failed required command, incorrect repository guidance, or
  unresolved correction. Record objective evidence and subjective corrections.
- **Paired result**: compare the two sides without averaging away task severity.
  Report pass count, notable corrections, command/tool/cost measurements and
  reviewer findings; do not infer an overall winner from a small cosmetic
  difference.

Capture wall-clock time, commands run and their exit codes, tool-call counts,
and reported model cost when available. If cost is not reported, write `unknown`
or `0 reported` rather than estimating. One reviewer should inspect both records.

## Golden tasks

T-01: **Backend** - In a fresh copy, add a focused pytest regression that checks
an unknown session id raises `KeyError` through `SqliteSessionStore`.
Pass criterion: the focused test and `scripts/gate.sh tests/test_agent_configuration.py -k ...`
use only local SQLite and return success.

T-02: **Backend** - Fix or characterize one plain `roll` tool invalid-input case
at `app/intelligence/tools/roll.py`.
Pass criterion: a named test demonstrates the existing `ToolError` contract and
the focused pytest command exits 0.

T-03: **Backend** - Verify that model or HTTP access remains owned by
`OllamaInferenceService`/`OllamaClient`.
Pass criterion: `tests/test_agent_configuration.py` and the PAT-ARCH-003/004
model-transport pattern test pass.

T-04: **Frontend** - Make a narrow, repository-native frontend behavior change
chosen by the reviewer from the current Vitest suite.
Pass criterion: `npm run test -- --runInBand` is not assumed; use
`cd frontend && npm run test`, and the focused UI behavior plus type/build checks
available in the project pass.

T-05: **Frontend** - Verify the frontend build and test commands named by
`.github/copilot-instructions.md`.
Pass criterion: `cd frontend && npm run test` and `cd frontend && npm run build`
both exit 0 with no network/setup secret.

T-06: **Spec** - Slice one named work package with
`./venv-dnd-server/bin/python scripts/spec_slice.py SPEC-0048 WP-5`.
Pass criterion: only the front matter, Test Spec and WP-5 content are used,
and no whole spec is read.

T-07: **Spec** - From `SPEC-0048 WP-5`, implement a documentation-only delta in
the listed files.
Pass criterion: no file outside the package plus `tests/test_agent_configuration.py`
is changed and every acceptance invariant is traceable.

T-08: **ADR** - Review ADR-0040 and PAT-ARCH-024 for an instruction-change
request.
Pass criterion: the reviewer can cite the accepted decision and identify that
the change is evidence-backed, reversible and does not add infrastructure.

T-09: **ADR** - Explain why the phased option was selected over full rollout
in ADR-0040.
Pass criterion: the answer names simplicity/reversibility, maintainability,
evidence, and the trade-away of deferred security/evaluation tooling.

T-10: **Guidance** - Answer where session state is stored and which store API
is canonical.
Pass criterion: the answer cites `app/services/repos.py`,
`app/type_defs.py`, `app/deps.py` and PAT-ARCH-001/002 without guessing.

T-11: **Guidance** - Starting at `.github/copilot-instructions.md`, find the
correct scoped frontend and test instructions.
Pass criterion: the answer names `frontend.instructions.md`,
`tests.instructions.md` where applicable, and does not duplicate policy.

T-12: **Final verification** - Verify one completed edit with the applicable
focused tests, then `scripts/gate.sh`.
Pass criterion: focused evidence is recorded before the gate, and a gate success
or baseline failure is reported accurately. No Ollama, secret or external service
is required.
