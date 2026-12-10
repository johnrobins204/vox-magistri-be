---
id: SPEC-0049
requirement: REQ-0062
adr: ADR-0041
status: draft
date: 2026-12-09
---

# Reconciled code-habits remediation

## 1. Requirement

[REQ-0062](../requirements/LOG.md#req-0062). Proposed ADR:
[ADR-0041](../adr/0041-reconciled-code-habits-remediation.md).

- The task text is the plan source; no matching file exists in
  `docs/from_consultant/`. Current measurements replace older cleanup baselines.
- Current Ruff policy is only `E,F,I,UP,B`, with `E501,B008` ignored and Python
  3.13; no global rule expansion is justified without per-rule counts and a
  focused PR.
- Classify assignments before deletion: aliases differ from registries,
  `TypeVar`/runtime typing constructs, Pydantic fields and compatibility exports.
  JSON/model `getattr` also differs from optional collaborator probing.
- Existing extraction, Protocol and test work overlaps SPEC-0047. WP-0 assigns
  committed/staged/unstaged/untracked ownership before edits.
- Implementation is blocked until a human accepts proposed ADR-0041 and any
  changed/new pattern; each PR covers one independently reversible boundary.

## 2. Test Spec

Tests use network-free fakes or in-memory SQLite. Structural checks name exact
files/symbols, never ban `Any`/`getattr` repository-wide, and cite the git command
and date for evidence. ADR-0041 and PAT-SPEC-001 are accepted; every production package still stops on
unowned overlap.

### WP-0

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-0.1 | Record Ruff config, scope and current per-candidate counts | Inventory exactly records `E,F,I,UP,B`, ignores `E501,B008`, `py313`, and `app tests scripts` scope | `tests/test_code_habits_inventory.py` |
| T-0.2 | Inventory named files, symbols and callers | Counts are the measured 1,400-line `repos.py`, 771-line `turn_workflow_service.py`, 312-line `game_mutation_service.py` and 163-line `adjudication.py`; extracted files and registries are identified without treating typing/runtime constructs as aliases | `tests/test_code_habits_inventory.py` |
| T-0.3 | Snapshot `git status --short`, staged names and unstaged names | Every changed/untracked cleanup surface has named package ownership or a stop condition | `docs/reviews/REQ-0062-code-habits-baseline.md` |
| T-0.4 | Classify every named assignment/probe | Each candidate is one of true alias, registry/typing construct, JSON/model access, collaborator probe, or uncertain compatibility surface | `docs/reviews/REQ-0062-code-habits-baseline.md` |

### WP-1

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-1.1 | Run current Ruff policy and reproduce its violation totals | A machine-readable baseline matches `pyproject.toml`; zero findings are not assumed for an unrun command | `tests/test_code_habits_inventory.py` |
| T-1.2 | Evaluate one extra rule in isolation | Count, autofix safety and affected files are recorded; reject unrelated migration | `tests/test_code_habits_inventory.py` |
| T-1.3 | Verify selected configuration | `pyproject.toml` is unchanged unless an accepted rule has a complete focused fix; Ruff still checks `app tests scripts` | `pyproject.toml`, `scripts/gate.sh` |

### WP-2

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-2.1 | Search imports/calls/exports for lowercase mutator names and `prepare_whole_plan` | A removed candidate has zero live internal callers and is not exported as required compatibility | `tests/test_cleanup_surfaces.py` |
| T-2.2 | Exercise six character mutation variants and whole-plan preparation | Canonical mutators and `prepare_plan` preserve copy, validation, audit and preview behavior | `tests/test_character_mutations.py`, `tests/test_action_economy_service.py` |
| T-2.3 | Distinguish registries/types | Registries, `TypedMutator`, `_ContractModel` and Pydantic/enum assignments remain | `tests/test_cleanup_surfaces.py` |

### WP-3

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-3.1 | Build runtime services and read workflow collaborators | Constructed dependencies are reachable through the declared constructor attribute only | `tests/test_build_services.py`, `tests/test_turn_workflow_service.py` |
| T-3.2 | Search `draft`, `draft_service`, `turn_draft` consumers | An alias is removed only after all callers and service-dict consumers use the canonical name | `tests/test_cleanup_surfaces.py` |
| T-3.3 | Regression on lifecycle | Draft start/update/preview/commit/cancel/restart retain outcomes | `tests/test_turn_draft_service.py`, `tests/test_turn_commit_workflow.py` |

### WP-4

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-4.1 | Inventory delegating store methods | `save_mutation_result` and plural audit methods are changed only where `SessionStore` and in-repo callers prove no compatibility need | `tests/test_cleanup_surfaces.py` |
| T-4.2 | Exercise canonical and candidate store methods | Unknown-id, audit, transaction and fresh-copy behavior remains unchanged | `tests/test_mutation_store.py`, `tests/test_sqlite_store.py`, `tests/test_repos_factory.py` |
| T-4.3 | Detect duplicate stores/transactions | One `SqliteSessionStore` still owns connection, lock and transaction boundary | `tests/test_patterns.py` |

### WP-5

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-5.1 | Exercise closed mutation union | Validated direct fields preserve 400/404/409/500 and copy-only preparation | `tests/test_game_mutation_service.py`, `tests/test_mutation_workflow.py` |
| T-5.2 | Exercise snapshot, Pydantic and JSON/list/dict variants | Existing serialization, defaults and independent copies remain observable | `tests/test_turn_workflow_projection.py`, `tests/test_sqlite_store.py` |
| T-5.3 | Name residual `getattr` sites | JSON/model compatibility sites and collaborator-probing sites remain separately classified; no global ban exists | `tests/test_cleanup_surfaces.py` |

### WP-6

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-6.1 | Exercise workflow preparation and commit | Explicit action-economy calls preserve preview, preparation, resolution and error mapping | `tests/test_action_economy_service.py`, `tests/test_turn_commit_workflow.py` |
| T-6.2 | Substitute a concrete service and test double | Both satisfy one named action-economy Protocol used by `TurnWorkflowService` | `tests/test_turn_workflow_service.py`, `tests/test_patterns.py` |
| T-6.3 | Retain invalid-collaborator behavior | Characterized errors remain; programmer errors are not treated as absence | `tests/test_turn_commit_workflow.py` |

### WP-7

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-7.1 | Exercise draft start/update/preview/lock/cancel/restart | Public lifecycle, revision, conflict and interview-error outcomes are unchanged | `tests/test_turn_draft_service.py`, `tests/test_turn_workflow_service.py` |
| T-7.2 | Substitute service and test double | One draft-lifecycle Protocol is used at the workflow boundary | `tests/test_patterns.py`, `tests/test_turn_draft_service.py` |
| T-7.3 | Exercise missing/invalid draft setup | Established fail-closed validation remains observable; capability probing is not mistaken for a JSON default | `tests/test_turn_commit_workflow.py` |

### WP-8

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-8.1 | Exercise available, unavailable and retryable planning | Guidance, retry text and fail-soft planner behavior remain unchanged | `tests/test_turn_draft_service.py`, `tests/test_turn_plan_guide.py` |
| T-8.2 | Substitute guide and test double | One plan-guide Protocol covers the proven call shape | `tests/test_turn_plan_guide.py`, `tests/test_patterns.py` |
| T-8.3 | Constructor validation | Missing optional planning is explicit at the boundary and unrelated optional collaborators are not included | `tests/test_turn_draft_service.py` |

### WP-9

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-9.1 | Exercise display/persistence failures | Narration/meta, Admin rows and retry remain byte-compatible | `tests/test_turn_workflow_display.py`, `tests/test_turn_commit_adjudication.py` |
| T-9.2 | Substitute concrete store/pipeline and test doubles | One display-boundary Protocol uses only public store/pipeline methods | `tests/test_turn_workflow_display.py`, `tests/test_patterns.py` |
| T-9.3 | Inspect display ownership | No helper reads `_registry`, `_modules` or other hidden collaborator state | `tests/test_patterns.py` |

### WP-10

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-10.1 | Compare residual inventory | Every remaining alias/probe is justified as compatibility, validated JSON/model access, or characterized optional collaboration | `tests/test_cleanup_surfaces.py` |
| T-10.2 | Run affected suites | All mutation, action-economy, draft, workflow, display and store tests pass | named suites from WP-2–WP-9 |
| T-10.3 | Run repository gate | `scripts/gate.sh` passes pytest, Ruff, Black and the frontend checks | `scripts/gate.sh` |
| T-10.4 | Re-check overlap | WP-0 owner decisions are updated; no unstaged/untracked overlap was overwritten | `docs/reviews/REQ-0062-code-habits-baseline.md` |

## 3. Work Packages

### WP-0: Freeze evidence and diff ownership
- **Code-writer:** Python Developer
- **Files:** `tests/test_code_habits_inventory.py` (new),
  `docs/reviews/REQ-0062-code-habits-baseline.md` (new), read-only evidence from
  `pyproject.toml`, `.github/workflows/ci.yml`, `scripts/gate.sh`,
  `app/services/`, `app/intelligence/`, `app/schemas/`, `app/models/` and
  `tests/test_patterns.py`.
- **Inputs:** Current checkout and task-supplied scope; no ownership is assumed
  before git evidence.
- **Outputs:** Dated command-backed Ruff/count/caller/class/ownership inventory,
  with named owners and stop decisions.
- **Acceptance criteria:** T-0.1–T-0.4 pass; no production edit. Uncertain
  aliases remain uncertain and unowned overlap is blocked.
- **Patterns:** PAT-SPEC-001 applies; ADR-0041 and PAT-SPEC-001 are accepted.

### WP-1: Measure Ruff and select configuration delta
- **Code-writer:** Python Developer
- **Files:** `tests/test_code_habits_inventory.py`,
  `pyproject.toml`, `.github/workflows/ci.yml`, `scripts/gate.sh`.
- **Inputs:** WP-0 evidence; proposed ADR-0041 accepted by a human; current Ruff
  selection and scopes are known.
- **Outputs:** Reproducible measurement and at most one justified rule with
  scoped fixes; otherwise test evidence and no config edit.
- **Acceptance criteria:** T-1.1–T-1.3 pass. Preserve current policy absent an
  accepted per-rule count/fix decision; no broad migration.
- **Patterns:** PAT-SPEC-001 applied; no pattern change.

### WP-2: Remove proven local runtime aliases
- **Code-writer:** Python Developer
- **Files:** `app/services/character_mutations.py`,
  `app/services/action_economy_service.py`, `tests/test_cleanup_surfaces.py`
  (new), `tests/test_character_mutations.py`,
  `tests/test_action_economy_service.py`.
- **Inputs:** WP-0 caller/export evidence, accepted ADR-0041, and these
  canonical names: `apply_*`, `prepare_plan`.
- **Outputs:** Remove only proven-unused six lowercase mutator aliases and
  `prepare_whole_plan`; add exact deletion/canonical-surface guards.
- **Acceptance criteria:** T-2.1–T-2.3 pass. Registries, typing/schema/model
  constructs and compatibility aliases remain; uncertainty blocks removal.
- **Patterns:** PAT-SPEC-001 applied; no pattern change.

### WP-3: Canonicalize workflow service wiring
- **Code-writer:** Python Developer
- **Files:** `app/services/build_services.py`,
  `app/services/turn_workflow_service.py`, `tests/test_build_services.py`,
  `tests/test_turn_workflow_service.py`, `tests/test_turn_draft_service.py`,
  `tests/test_turn_commit_workflow.py`, `tests/test_cleanup_surfaces.py`.
- **Inputs:** WP-0 ownership and consumer evidence; accepted ADR-0041; current
  constructor accepts the draft dependency explicitly.
- **Outputs:** Remove dynamic `turn.draft`/`turn.turn_draft` or equivalent
  assignments only after every caller uses the declared `draft_service` shape;
  ratchet the exact wiring guard.
- **Acceptance criteria:** T-3.1–T-3.3 pass; lifecycle, route and service-locator
  behavior is unchanged. Dirty overlap stops the package.
- **Patterns:** PAT-SPEC-001 applied; no pattern change.

### WP-4: Resolve store delegation aliases
- **Code-writer:** Python Developer
- **Files:** `app/services/repos.py`, `app/type_defs.py`,
  `tests/test_cleanup_surfaces.py`, `tests/test_mutation_store.py`,
  `tests/test_sqlite_store.py`, `tests/test_repos_factory.py`,
  `tests/test_patterns.py`.
- **Inputs:** WP-0 classifies `save_mutation_result` and
  `list_mutation_audits` as compatibility candidates; accepted ADR-0041;
  current `SessionStore` callers and audit semantics are available.
- **Outputs:** Retain or remove each delegating method based on proven
  public/internal caller evidence; update Protocol and exact store guards only
  for the chosen canonical surface.
- **Acceptance criteria:** T-4.1–T-4.3 pass. One transaction owner and current
  behavior remain; never remove unproven compatibility methods wholesale.
- **Patterns:** PAT-SPEC-001, PAT-ARCH-001 and PAT-ARCH-002 applied.

### WP-5: Narrow validated JSON/model access
- **Code-writer:** Python Developer
- **Files:** `app/services/game_mutation_service.py`,
  `app/services/turn_workflow_projection.py`, `app/services/turn_workflow_service.py`,
  `tests/test_game_mutation_service.py`, `tests/test_mutation_workflow.py`,
  `tests/test_turn_workflow_projection.py`, `tests/test_sqlite_store.py`,
  `tests/test_cleanup_surfaces.py`.
- **Inputs:** WP-0 differentiates closed Pydantic models from dict/list/JSON
  compatibility and collaborator probing; accepted ADR-0041.
- **Outputs:** Replace `getattr` only where a validated static field contract
  proves direct access; preserve or improve explicit validation at mixed-shape
  boundaries. No collaborator capability probing is changed in this package.
- **Acceptance criteria:** T-5.1–T-5.3 pass. Keep justified compatibility
  access, exercise invalid input, and add no global getattr rule.
- **Patterns:** PAT-SPEC-001 and PAT-ARCH-005 applied; no pattern change.

### WP-6: Type one action-economy collaborator boundary
- **Code-writer:** Python Developer
- **Files:** `app/type_defs.py`, `app/services/turn_workflow_service.py`,
  `app/services/action_economy_service.py`,
  `tests/test_action_economy_service.py`, `tests/test_turn_commit_workflow.py`,
  `tests/test_turn_workflow_service.py`, `tests/test_patterns.py`.
- **Inputs:** WP-0 records concrete action-economy and test-double call shapes;
  accepted ADR-0041 and proposed PAT-SPEC-001; no other collaborator conversion
  is part of this package.
- **Outputs:** One narrowly named Protocol for the
  `TurnWorkflowService` action-economy boundary, adopted by constructor and
  tests; direct/public calls replace only proven action-economy capability probes.
- **Acceptance criteria:** T-6.1–T-6.3 pass. One Protocol/PR; preparation,
  resolution, rollback and errors stay unchanged; other contracts are excluded.
- **Patterns:** PAT-SPEC-001 and PAT-ARCH-021 applied; no pattern change.

### WP-7: Type one draft-lifecycle collaborator boundary
- **Code-writer:** Python Developer
- **Files:** `app/type_defs.py`, `app/services/turn_workflow_service.py`,
  `app/services/turn_draft_service.py`,
  `tests/test_turn_draft_service.py`, `tests/test_turn_workflow_service.py`,
  `tests/test_turn_commit_workflow.py`, `tests/test_patterns.py`.
- **Inputs:** Accepted ADR-0041; WP-0 call inventory and characterized optional
  draft behavior; the action-economy boundary is not otherwise modified.
- **Outputs:** One draft-lifecycle Protocol and its exact workflow use. Convert
  only probes for methods that the canonical draft service owns; explicitly
  retain optional construction where behavior requires it.
- **Acceptance criteria:** T-7.1–T-7.3 pass. Draft lifecycle behavior is
  unchanged; no other collaborator typing is bundled in.
- **Patterns:** PAT-SPEC-001 and PAT-ARCH-022 applied; no pattern change.

### WP-8: Type one plan-guide collaborator boundary
- **Code-writer:** Python Developer
- **Files:** `app/type_defs.py`, `app/services/turn_draft_service.py`,
  `app/services/turn_plan_guide.py`,
  `tests/test_turn_draft_service.py`, `tests/test_turn_plan_guide.py`,
  `tests/test_patterns.py`.
- **Inputs:** Accepted ADR-0041; WP-0 documents the real guide and unavailable
  planner behavior; no draft-lifecycle edits beyond the already typed boundary.
- **Outputs:** One narrow plan-guide Protocol plus constructor/call adoption.
  Replace only guide availability probing whose fallback is already tested.
- **Acceptance criteria:** T-8.1–T-8.3 pass. Planner success/unavailable/retry
  semantics stay exact; unrelated contracts are excluded.
- **Patterns:** PAT-SPEC-001 and PAT-ARCH-020 applied; no pattern change.

### WP-9: Type the display boundary
- **Code-writer:** Python Developer
- **Files:** `app/type_defs.py`, `app/services/turn_workflow_display.py`,
  `tests/test_turn_workflow_display.py`,
  `tests/test_turn_commit_adjudication.py`, `tests/test_patterns.py`.
- **Inputs:** Accepted ADR-0041; characterized display/persistence failures and
  a complete inventory of public store/pipeline calls.
- **Outputs:** One Protocol boundary for display-only store/pipeline
  collaboration; replace only collaborator probing at this extracted helper
  boundary while retaining explicit fail-soft catches.
- **Acceptance criteria:** T-9.1–T-9.3 pass. No private access; narration,
  save failure, Admin/retry behavior and commit ownership remain exact.
- **Patterns:** PAT-SPEC-001 and PAT-ARCH-022/023 applied; no pattern change.

### WP-10: Close residuals and verify
- **Code-writer:** Python Developer
- **Files:** `tests/test_cleanup_surfaces.py`,
  `docs/reviews/REQ-0062-code-habits-baseline.md`, `scripts/gate.sh`,
  all files changed by WP-1–WP-9 for removal reconciliation.
- **Inputs:** WP-0–WP-9 evidence and package diffs; accepted ADR-0041 and any
  approved pattern change; no unresolved file-owner conflicts.
- **Outputs:** Ratcheted residual inventory, updated overlap closure, and focused
  deletion of only newly proven alias/probe remnants. Final package runs the
  complete gate.
- **Acceptance criteria:** T-10.1–T-10.4 pass. No uncertain surface is silently
  removed; compatibility exceptions and JSON/model accesses are documented;
  full gate is green. Any failed behavior assertion reopens the owning package.
- **Patterns:** PAT-SPEC-001 and all boundary patterns named in WP-4–WP-9 apply.

## 4. Other Details
- **Risks:** Dirty-tree collision, false alias classification, and changing
  deliberate fail-soft fallback/collaborator compatibility.
- **Rollback plan:** Revert the single PR/package and restore its exact inventory;
  never combine collaborator boundaries in one rescue commit.
- **Patterns applied/created:** proposed PAT-SPEC-001 plus PAT-ARCH-001/002/005/020/021/022/023; none created or accepted.
- **Non-goals:** Production hardening, dependencies, schema/public API redesign,
  storage redesign, frontend work, broad lint bans, or behavior-changing cleanup.
