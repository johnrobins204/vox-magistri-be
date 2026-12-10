---
id: SPEC-0047
requirement: REQ-0059
adr: ADR-0038
status: draft
date: 2026-12-09
---

# Behavior-preserving cleanup sprint

## 1. Requirement

[REQ-0059](../requirements/LOG.md#req-0059). ADR:
[ADR-0038](../adr/0038-cleanup-sprint-sequencing.md).
Amended by [REQ-0060](../requirements/LOG.md#req-0060) and
[ADR-0039](../adr/0039-cleanup-regression-linters.md).

- All seven cleanup packages are authorized for implementation in order.
- Preserve public response, fallback, audit, display-retry, atomicity and
  persistence behavior; cleanup is behavior-first and never a rewrite.
- Use one `AdjudicationPipeline` for adjudication/narration and one typed
  mutation registry; extract helpers without changing their ownership boundary.
- One `SqliteSessionStore` retains the connection, lock, transactions and
  PAT-ARCH-002 API; `TurnWorkflowService` retains PAT-ARCH-020/021/022 ownership.
- WP-1 MUST land narrow AST/text regression guards before production cleanup;
  characterization tests preserve behavior not safely expressible as structure.

## 2. Test Spec

Python tests run offline with focused fakes or in-memory SQLite. Structural
checks use named-scope AST/text rules in `tests/test_patterns.py`; behavioral
checks use characterization tests and never test the choice of extraction file.
Each package runs its named set and the full suite runs after WP-7.

### WP-1

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-1.1 | Pipeline success and adjudicator/narrator failures | The two-stage call count, fallback labels, deterministic fallback and metadata remain exact | `tests/test_adjudication_pipeline.py` |
| T-1.2 | `/narrate` ordinary and `last-turn` success/failure | Existing text, metadata, selected committed turn, fail-soft display persistence and retryable Admin row remain observable | `tests/test_narrate_last_turn.py`, `tests/test_tool_calling.py` |
| T-1.3 | Mutation registry, prepare, commit and error mapping | One copy-only preparation, one audited commit, and existing 400/404/409/500 outcomes remain stable | `tests/test_game_mutation_service.py`, `tests/test_mutation_workflow.py` |
| T-1.4 | Store and workflow transaction/display behavior | Commit rollback counts, message linkage, display status and draft revision behavior are captured before extraction | `tests/test_turn_store.py`, `tests/test_turn_commit_workflow.py` |
| T-1.5 | Canonical exports and registry/alias inventory | Five parser aliases, the last-turn state alias, two mutation registries plus three registry aliases, and five mutation method aliases are exactly inventoried; canonical names remain available | `tests/test_patterns.py` |
| T-1.6 | Named collaborator annotations and private access | Only the inventoried flexible annotations and display/adjudication private attributes at the named boundaries are accepted; unrelated `dict`, `Any`, `object` and private names are not banned | `tests/test_patterns.py` |
| T-1.7 | Dead-code and decomposition inventory | Existing writer/model/prompt cleanup absence guards remain green, the new proven-dead/candidate inventory is exact, and the two hotspot line ceilings do not grow | `tests/test_patterns.py`, `tests/test_adjudication_cleanup.py`, `tests/test_prompt_cleanup.py` |

### WP-2

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-2.1 | Ordinary `/narrate` with adjudication enabled | Exactly the canonical pipeline performs adjudication and narration; fallback metadata and result shape are preserved | `tests/test_adjudication_pipeline.py`, `tests/test_tool_calling.py` |
| T-2.2 | `/narrate last-turn` success | One bounded committed `AdjudicationState` reaches the pipeline; no authoritative state or display row changes | `tests/test_narrate_last_turn.py` |
| T-2.3 | Either model stage fails during last-turn narration | Existing adjudicator/narrator fallback is distinguished; final display remains retryable where previously required | `tests/test_narrate_last_turn.py` |
| T-2.4 | Adjudication canonical path | Named callers use the canonical pipeline/export inventory and no second two-stage implementation appears | `tests/test_patterns.py` |

### WP-3

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-3.1 | Import and dispatch through canonical adjudication names | Canonical parser/state names work; removed aliases are absent and have no in-repo callers | `tests/test_adjudication_pipeline.py` |
| T-3.2 | All closed-union mutation variants | One typed registry dispatches every variant with no string/type duplicate and preserves one audit | `tests/test_game_mutation_service.py` |
| T-3.3 | Public mutation operation and audit reads | Canonical methods alone provide existing results/errors; removed method aliases have no callers | `tests/test_game_mutation_service.py`, `tests/test_game_mutation_api.py` |
| T-3.4 | Alias and registry guard ratchet | Removed names/exports stay absent and exactly one typed mutation registry dispatches all union variants | `tests/test_patterns.py` |

### WP-4

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-4.1 | Canonical typed collaborators and invalid inputs | Missing/invalid collaborators or state fail at the documented boundary without `getattr`/shape recovery | `tests/test_adjudication_pipeline.py`, `tests/test_narrate_last_turn.py` |
| T-4.2 | Domain, validation, infrastructure and unknown failures | Each maps to its established user-visible outcome; only deliberate fail-soft boundaries catch `Exception` | `tests/test_game_mutation_service.py`, `tests/test_turn_workflow_service.py` |
| T-4.3 | Store/tool display persistence failures | Retryable display and Admin-error behavior remains intact while actual programmer errors are not silently reclassified | `tests/test_narrate_last_turn.py`, `tests/test_turn_commit_workflow.py` |
| T-4.4 | Targeted collaborator contract guard | `AdjudicationPipeline`, `GameMutationService` and `TurnWorkflowService` constructor collaborators, plus narrate/workflow boundary results, are explicit types/Protocols rather than flexible dict/object contracts | `tests/test_patterns.py` |

### WP-5

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-5.1 | Row conversion and SQL-preparation helpers | Helper output equals current message/entity/note/audit and turn-draft behavior, including independent copies | `tests/test_sqlite_store.py`, `tests/test_turn_store.py` |
| T-5.2 | Mutation and turn commit failure | Each transaction rolls back state, audit and messages exactly once; no helper opens a transaction or acquires another lock | `tests/test_mutation_store.py`, `tests/test_turn_store.py` |
| T-5.3 | Public store operations after extraction | `SessionStore` methods retain signatures, unknown-id errors and `:memory:` behavior | `tests/test_repos_factory.py`, `tests/test_single_session_model.py` |
| T-5.4 | Store ownership and size | Only `SqliteSessionStore` owns SQLite connection/lock/transactions; `repos.py` is at most 1,400 lines and `repo_helpers.py` at most 500 | `tests/test_patterns.py` |

### WP-6

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-6.1 | Display narration and failure recording | Extracted helpers preserve pipeline/tool dispatch, metadata, retry persistence and Admin rows | `tests/test_turn_commit_adjudication.py`, `tests/test_turn_commit_workflow.py` |
| T-6.2 | Committed display/result projection | Existing committed, completed/rejected, encounter and message-id fields are byte-equivalent in JSON | `tests/test_turn_workflow_service.py`, `tests/test_turn_commit_workflow.py` |
| T-6.3 | Draft commit ownership | Only the workflow orchestrates commit; PAT-ARCH-020/021/022 validation and atomicity remain intact on success and failure | `tests/test_turn_workflow_service.py`, `tests/test_turn_store.py` |
| T-6.4 | Display/adjudication ownership and size | Helpers cannot access `_registry`/`_modules` or hidden collaborator state; `turn_workflow_service.py` is at most 800 lines, display 350 and projection 250 | `tests/test_patterns.py` |

### WP-7

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-7.1 | Removed alias, registry, compatibility and helper inventory | Repository search has no live caller/import/export and pattern linters assert canonical surfaces, dead-symbol absence and decomposition ownership | `tests/test_cleanup_surfaces.py` (new), `tests/test_patterns.py` |
| T-7.2 | Full behavior after removals | Named cleanup tests plus `pytest -q` pass; no endpoint, tool, commit, retry or audit behavior changes | `tests/test_cleanup_surfaces.py`, full suite |

## 3. Work Packages

### WP-1: Install cleanup guards and lock behavior

- **Code-writer:** Python Developer
- **Files:** `tests/test_adjudication_pipeline.py`,
  `tests/test_narrate_last_turn.py`, `tests/test_tool_calling.py`,
  `tests/test_game_mutation_service.py`, `tests/test_mutation_workflow.py`,
  `tests/test_turn_store.py`, `tests/test_turn_commit_workflow.py`,
  `tests/test_patterns.py`, `tests/test_adjudication_cleanup.py`,
  `tests/test_prompt_cleanup.py`.
- **Inputs:** Current production behavior; Python `ast`; named targets
  `app/intelligence/adjudication.py`, `app/services/adjudication_pipeline.py`,
  `app/intelligence/tools/narrate.py`,
  `app/services/game_mutation_service.py`,
  `app/services/turn_workflow_service.py`, `app/services/repos.py`.
- **Outputs:** Characterization assertions for T-1.1–T-1.4; named-scope AST/text
  inventories for T-1.5–T-1.7. Record canonical exports, the current exact alias
  and registry sets, flexible collaborator annotations, allowed `_registry`/
  `_modules` display access, proven-dead paths/symbols, and 1,850/1,150 baseline
  line ceilings for the two existing hotspot files.
- **Acceptance criteria:** No production file changes. T-1.1–T-1.7 pass against
  the pre-cleanup tree. Each intended later removal can ratchet an inventory to
  canonical final state; guards fail on additions or unreviewed movement. Rules
  target only listed modules/symbols/signatures and MUST NOT ban flexible
  container types or private attributes repository-wide. Behavior with no safe
  structural predicate is covered only by its characterization test.
- **Patterns used/created:** PAT-SPEC-001 created previously; PAT-ARCH-002/018/022/023 applied.

### WP-2: Consolidate adjudication and narration

- **Code-writer:** Python Developer
- **Files:** `app/services/adjudication_pipeline.py`,
  `app/intelligence/adjudication.py`, `app/intelligence/tools/narrate.py`,
  `app/services/turn_workflow_service.py`,
  `tests/test_adjudication_pipeline.py`, `tests/test_narrate_last_turn.py`,
  `tests/test_tool_calling.py`, `tests/test_patterns.py`.
- **Inputs:** The characterized pipeline is the canonical two-stage
  implementation; `/narrate` has access to injected inference and a committed
  store/input boundary; no mechanics may run during narration.
- **Outputs:** Ordinary and last-turn `/narrate` paths assemble copied bounded
  `AdjudicationState` and invoke `AdjudicationPipeline`; duplicate two-stage
  parsing/prompt logic and competing fallback assembly are removed. The workflow
  uses the same canonical path without changing commit ownership.
- **Acceptance criteria:** T-2.1–T-2.4 pass. Public text/meta fields, bounded
  canon context, committed-turn selection and retryable failure behavior remain
  unchanged; narration performs no authoritative mutation. Update the WP-1
  inventory in this package to require one adjudication path.
- **Patterns used/created:** PAT-ARCH-003/015/020/022/023 and PAT-SPEC-001 applied; none created.

### WP-3: Remove aliases and duplicate mutation registries

- **Code-writer:** Python Developer
- **Files:** `app/intelligence/adjudication.py`,
  `app/services/game_mutation_service.py`,
  `tests/test_adjudication_pipeline.py`,
  `tests/test_game_mutation_service.py`, `tests/test_game_mutation_api.py`,
  `tests/test_patterns.py`.
- **Inputs:** WP-1 inventory proves in-repo usage; canonical parser/state names and
  the closed mutation command union are available.
- **Outputs:** Remove the five adjudication parser aliases, last-turn state alias,
  alternate game-mutation registries, and mutation/audit method aliases; update
  callers to the single canonical surface and one type-keyed registry.
- **Acceptance criteria:** T-3.1–T-3.4 pass. `__all__`, imports and runtime calls
  expose canonical names only; every union member still dispatches once and
  existing API/audit results and exceptions remain unchanged. Ratchet the
  export/registry inventory to the single canonical state in this package.
- **Patterns used/created:** PAT-ARCH-018/023 and PAT-SPEC-001 applied; none created.

### WP-4: Narrow collaborator types and exception boundaries

- **Code-writer:** Python Developer
- **Files:** `app/type_defs.py`, `app/services/adjudication_pipeline.py`,
  `app/intelligence/tools/narrate.py`, `app/services/game_mutation_service.py`,
  `app/services/turn_workflow_service.py`,
  `tests/test_adjudication_pipeline.py`, `tests/test_narrate_last_turn.py`,
  `tests/test_game_mutation_service.py`, `tests/test_turn_workflow_service.py`,
  `tests/test_turn_commit_workflow.py`, `tests/test_patterns.py`.
- **Inputs:** Canonical collaborators and results are defined by existing
  Pydantic models, `SessionStore` and `InferenceService`; WP-1 identifies
  intentionally fail-soft paths.
- **Outputs:** Small purpose-built `Protocol` types or existing protocols cover
  constructor dependencies and tool/store access; dictionary/model compatibility
  branches are replaced by explicit validation. Catch lists distinguish domain,
  validation and documented infrastructure failures, with generic catches
  retained only at observable fail-soft persistence/narration boundaries.
- **Acceptance criteria:** T-4.1–T-4.4 pass. No removed-caller compatibility is
  added; unexpected programmer errors are not reported as domain conflicts.
  Existing retry, fallback and error payloads remain byte-compatible. Update the
  targeted annotation inventory to require typed/Protocol collaborators, while
  retaining characterization for generic-catch behavior.
- **Patterns used/created:** PAT-ARCH-001/002/018/020/023 and PAT-SPEC-001 applied; none created.

### WP-5: Extract repository helpers under shared transaction ownership

- **Code-writer:** Python Developer
- **Files:** `app/services/repos.py`, `app/services/repo_helpers.py` (new),
  `tests/test_sqlite_store.py`, `tests/test_mutation_store.py`,
  `tests/test_turn_store.py`, `tests/test_repos_factory.py`,
  `tests/test_single_session_model.py`, `tests/test_patterns.py`.
- **Inputs:** `SqliteSessionStore` remains the sole owner of its SQLite
  connection, lock, migration and `SessionStore` methods; current row shapes and
  atomic operations are characterized.
- **Outputs:** Move cohesive pure row conversion, JSON/deep-copy validation and SQL
  preparation into helper functions. Transaction-oriented helpers accept an
  existing connection only when called inside the store's existing lock and
  transaction boundary; they do not instantiate stores or commit independently.
- **Acceptance criteria:** T-5.1–T-5.4 pass. `repos.py` and `repo_helpers.py`
  satisfy the ownership, line ceilings and no-independent-transaction guards;
  one connection, lock and public method surface remain. Every failure
  rolls back the same state/audit/message set and returns fresh independent
  values.
- **Patterns used/created:** PAT-ARCH-001/002/008/018 and PAT-SPEC-001 applied; none created.

### WP-6: Extract workflow helpers without moving ownership

- **Code-writer:** Python Developer
- **Files:** `app/services/turn_workflow_service.py`,
  `app/services/turn_workflow_display.py` (new),
  `app/services/turn_workflow_projection.py` (new),
  `tests/test_turn_workflow_service.py`,
  `tests/test_turn_commit_adjudication.py`,
  `tests/test_turn_commit_workflow.py`, `tests/test_patterns.py`.
- **Inputs:** `TurnWorkflowService` owns draft commit orchestration; PAT-ARCH-020,
  PAT-ARCH-021 and PAT-ARCH-022 retain their current validation/economy/store
  boundaries and the characterized display behavior.
- **Outputs:** Extract display narration, display-state persistence and pure
  committed-result projection/snapshot helpers. The service remains the sole
  orchestrator for draft lock, preflight, authoritative commit and display
  sequencing; extracted code receives explicit collaborators and returns copies.
- **Acceptance criteria:** T-6.1–T-6.4 pass. No helper commits a turn or mutates
  economy. Result JSON, message linkage, retry behavior and rollback remain
  unchanged. Display helpers use public collaborator APIs only; owner modules
  and extracted files satisfy the named line ceilings.
- **Patterns used/created:** PAT-ARCH-002/018/020/021/022/023 and PAT-SPEC-001 applied; none
  created.

### WP-7: Remove proven dead and stray code

- **Code-writer:** Python Developer
- **Files:** `app/intelligence/adjudication.py`,
  `app/services/game_mutation_service.py`, `app/services/adjudication_pipeline.py`,
  `app/intelligence/tools/narrate.py`, `app/services/repos.py`,
  `app/services/turn_workflow_service.py`, `tests/test_cleanup_surfaces.py` (new),
  `tests/test_patterns.py`.
- **Inputs:** Earlier packages have landed, the focused suite and repository
  reference inventory prove each candidate has no live caller/export, and each
  remaining broad boundary has an explicit observable reason.
- **Outputs:** Delete obsolete aliases, compatibility branches, unused helpers,
  stale imports/constants and stray duplicate code found in the named cleanup
  targets; update the canonical-surface test inventory.
- **Acceptance criteria:** T-7.1–T-7.2 pass and the full suite succeeds. All
  WP-1 dead-code inventories now require absence where removal was proved, and
  prior alias/registry/type/access/size checks remain green. No
  endpoint, tool, response field, audit, fallback, transaction or ownership
  change is accepted; any candidate lacking proof remains out of scope.
- **Patterns used/created:** PAT-ARCH-002/018/020/021/022/023 and PAT-SPEC-001 applied; none
  created.

## 4. Other Details (at most ten lines)
- **Risks:** Alias removal may expose external callers; fail-soft narration and store rollback are easy to alter during extraction.
- **Rollback plan:** Revert the independently landed package commit; do not combine package changes or include compatibility shims in later packages.
- **Patterns applied/created:** PAT-ARCH-001/002/003/008/015/018/020/021/022/023 and proposed PAT-SPEC-001; no new pattern in this update.
- **Non-goals:** New features, frontend changes, schema/public API changes, model/prompt redesign, storage redesign, or unrelated cleanup.
