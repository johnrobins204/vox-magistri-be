---
id: ADR-0041
status: accepted
date: 2026-12-09
requirement: REQ-0062
supersedes: null
superseded_by: null
---

# Reconcile code-habits remediation against the current tree

## Context

REQ-0062 asks for review of a consultant plan whose file is not present in the
repository. The current task therefore supplies the plan scope. ADR-0038,
ADR-0039 and SPEC-0047 describe overlapping cleanup work, but their baselines
are stale: they cite `repos.py` at 1,789/1,834 lines and
`turn_workflow_service.py` at 1,058/1,118, while the current files are exactly
1,400 and 771 lines. The extracted `repo_helpers.py`,
`turn_workflow_display.py` and `turn_workflow_projection.py`, canonical parser
names, one mutation type registry, Protocols and PAT-SPEC-001 guards already
exist. Implementing a plan from the older inventory would risk duplicating or
reversing current work, including uncommitted work that is not distinguishable
from baseline without `git status` and `git diff`.

Applicable patterns are PAT-ARCH-002/018/020/021/022/023 and proposed
PAT-SPEC-001. They preserve store, mutation and workflow ownership and require
targeted guards before cleanup. No accepted pattern is changed.

## Decision Drivers

| Dimension | Weight | Why it matters here |
|---|---:|---|
| Simplicity / smallest-edit fit | 3 | REQ-0062 is a corrective delta over an existing proposed cleanup, not a rewrite. |
| Reversibility | 3 | Aliases, Protocols and exception behavior need isolated rollback units. |
| Maintainability for one part-time person | 3 | A verified inventory is more useful than another broad cleanup narrative. |
| Reuse of existing patterns/dependencies | 2 | Ruff, pytest, AST checks and PAT-SPEC-001 already exist. |
| Fun / learning value | 2 | Focused typing and AST inventory are useful bounded learning. |
| Performance / scalability | 1 | No runtime or scale requirement exists. |
| Security hardening | 1 | No production-hardening scope is requested. |
| Behavior preservation | 3 | Commit, display retry, audit and persistence semantics are observable today. |
| Evidence precision | 3 | Counts and classifications must be mechanically reconciled, not copied from the plan. |
| Dirty-tree and overlap safety | 3 | Current extracted files and SPEC-0047 guards overlap the requested surfaces. |

## Considered Options

1. Reconcile to a delta-only, test-first sequence: capture baseline/worktree
   facts, preserve current Ruff configuration, classify each alias and probe,
   then convert one collaborator boundary per PR.
2. Restart ADR-0038/SPEC-0047 as originally planned using their prior counts and
   package list.
3. Apply repository-wide Ruff rules, ban `Any`/`getattr`, and convert all
   collaborators to Protocols in one cleanup.
4. Keep the proposed cleanup documents unchanged and perform no remediation.

## Rubric Scoring

Scores are 1 (poor) to 5 (strong); each cell is grounded in the cited files.

| Option | Simplicity | Reversibility | Maintainability | Reuse | Fun | Perf | Security | Behavior | Evidence | Worktree | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1. Delta-only | 5 — edits only proven residuals | 5 — one boundary per PR | 5 — inventory and narrow guards remain local | 5 — uses pyproject, pytest and PAT-SPEC-001 | 4 — useful typing without framework work | 3 — runtime shape unchanged | 3 — no hardening added | 5 — behavior locks precede edits | 5 — uses measured current counts | 5 — explicitly snapshots overlap | **114** |
| 2. Old plan | 2 — repeats completed moves | 2 — broad package assumptions can collide | 3 — intent is useful but inventory is stale | 4 — reuses ADR-0038 constraints | 3 — mostly repeats current extraction | 3 — no measured effect | 3 — no hardening | 3 — tests exist, but targets moved | 2 — quoted baselines no longer match | 1 — does not classify current work | **59** |
| 3. Broad rewrite | 1 — crosses config and many boundaries | 1 — one large typing/lint failure domain | 3 — could improve types if it survives | 2 — adds rule policy not present in pyproject | 3 — broad tooling exercise | 3 — no measured gain | 3 — unrelated to hardening | 2 — duck-typed fallbacks move together | 2 — conflates JSON and collaborators | 1 — maximum dirty-tree collision | **46** |
| 4. Do nothing | 5 — no edit | 5 — no rollback | 1 — known residual probes and aliases remain | 5 — no stack change | 2 — no remediation learning | 3 — no effect | 3 — no effect | 5 — preserves behavior | 1 — leaves stale plans unresolved | 1 — leaves overlap unclassified | **74** |

## Decision Outcome

Choose option 1 (114 points). SPEC-0049 will supersede the *inventory and package
shape* in SPEC-0047, while ADR-0038 and ADR-0039 continue to supply the
behavior-preservation and targeted-linter decisions. Work must be split by
verified ownership boundary:

1. freeze an exact baseline and `git status`/`git diff` overlap inventory;
2. test and remove only proven aliases, not type variables, registries or
   Pydantic/JSON assignments;
3. retain the Ruff selection `E,F,I,UP,B` and only add a rule after a
   repository count plus scoped failing test demonstrates the invariant;
4. distinguish dynamic JSON/model field access from callable collaborator
   probing; first convert a probing boundary and preserve its compatibility
   behavior tests;
5. introduce one Protocol boundary per PR only where at least two concrete
   callers or test doubles use the same contract;
6. close remaining residuals and rerun the full gate.

The trade-off is slower apparent progress and several small PRs, chosen because
the expensive failure mode is colliding with already-present cleanup work.

## Consequences

- Positive: every consultant claim is reduced to a measured baseline, named
  file, or intentionally rejected proposal.
- Positive: actual aliases such as the six unused lowercase function names in
  `character_mutations.py`, `prepare_whole_plan`, the workflow draft attributes
  assigned in `build_services.py`, and delegating store method aliases can be
  reviewed separately from `TypedMutator`, `_ContractModel`, `TYPE_REGISTRY`
  and `MUTATOR_REGISTRY`.
- Positive: `getattr` on validated model/JSON data is not treated as identical
  to collaborator capability probing in `turn_workflow_service.py`,
  `turn_draft_service.py` and `turn_workflow_display.py`.
- Negative: `git` evidence remains a mandatory WP-0 prerequisite because static
  file reads cannot determine whether the overlapping code is committed,
  staged, unstaged or untracked.
- Risk: Ruff has no `ANN`, `ARG`, `C4`, `SIM`, `PLR` or `RUF` selection today;
  enabling those globally can create a large unrelated migration. Rule changes
  therefore require per-rule counts and focused PRs.
- Follow-up: create no runtime behavior or Protocol until ADR-0041 and any
  PAT-SPEC-001 change receive human acceptance.

## Pattern Impact

Use PAT-SPEC-001, status `proposed`, and PAT-ARCH-002/018/020/021/022/023
without changing them. No new pattern is required. SPEC-0049 is the proposed
test-spec-first implementation plan; no production implementation is
authorized by this ADR.
