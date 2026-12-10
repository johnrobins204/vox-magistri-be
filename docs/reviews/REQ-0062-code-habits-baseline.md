# REQ-0062 code-habits baseline

WP-0 snapshot for SPEC-0049. Measured on **2026-12-09T21:58:24-05:00**
at repository root `/home/johnro/vox-magistri-be`. This file inventories; it
does not authorize production cleanup.

## Evidence and commands

| Claim | Command/evidence |
|---|---|
| Timestamp | `date -Iseconds` -> `2026-12-09T21:58:24-05:00` |
| Hotspot/extracted line counts | `wc -l <exact paths listed below>` |
| Ruff/Black outcome | `./venv-dnd-server/bin/ruff check app tests scripts` -> `All checks passed!`; `./venv-dnd-server/bin/black --check app tests scripts` -> `276 files would be left unchanged.` |
| Candidate counts | `./venv-dnd-server/bin/pytest -q tests/test_code_habits_inventory.py`; the test's AST scanner covers every `.py` under `app/services`, `app/intelligence`, `app/schemas`, and `app/models` (86 files). |
| Worktree snapshot | `git status --short`, `git diff --cached --name-status`, `git diff --name-status`, and `git ls-files --others --exclude-standard` |

The AST scanner definition is executable in
`tests/test_code_habits_inventory.py`; line totals use `str.splitlines()`, which
agrees with `wc -l` for the named files.

## T-0.1: Ruff configuration and actual scope

`pyproject.toml` (verified by `tomllib`) declares:

- `target-version = "py313"`
- `select = ["E", "F", "I", "UP", "B"]`
- `ignore = ["E501", "B008"]`
- Ruff/Black line length `100`

Ruff version is `0.9.3`. The local gate and CI both run
`ruff check app tests scripts` and `black --check app tests scripts`;
`scripts/gate.sh` uses those same arguments through the venv paths. The Ruff
scope is therefore exactly `app`, `tests`, and `scripts`, not the repository,
not `docs`, and not `frontend`. No `ANN`, `ARG`, `C4`, `SIM`, `PLR`, or `RUF`
family is selected.

Current per-candidate measured counts in that scope are:

| Candidate | Count |
|---|---:|
| `getattr(...)` calls in the 86-file inventory | 118 |
| `callable(getattr(...))` probes | 9 |
| broad `Exception`/bare exception handlers | 47 |
| pass-only silent exception swallows | 6 |
| log-only broad handlers (not silently swallowed) | 10 |
| explicitly inventoried `Any` collaborator parameters at the named boundaries | 19 |

These are measurements, not proposed global lint bans.

## T-0.2: named files, callers, extraction, and registries

| Current file | Lines | Ownership/evidence |
|---|---:|---|
| `app/services/repos.py` | 1,400 | sole SQLite store/connection/transaction owner; PAT-ARCH-002 guard remains |
| `app/services/turn_workflow_service.py` | 771 | workflow orchestrator; extracted display/projection helpers are live |
| `app/services/game_mutation_service.py` | 312 | typed mutation boundary; one `TYPE_REGISTRY` |
| `app/intelligence/adjudication.py` | 163 | pure adjudication assembly/parsing surface |
| `app/services/repo_helpers.py` | 500 | extracted pure repo helpers |
| `app/services/turn_workflow_display.py` | 323 | extracted display/persistence boundary |
| `app/services/turn_workflow_projection.py` | 156 | extracted committed-result projection |

Existing canonical parser symbols in `adjudication.py` are
`parse_adjudicator_output`, `parse_narrator_output`, `_parse_fenced_json`,
`assemble_adjudication_state`, and `assemble_last_turn_adjudication_state`.
There is one parser path and no remaining named parser aliases from the earlier
cleanup.

Registry/typing facts:

- `MUTATOR_REGISTRY` in `character_mutations.py` is a runtime string registry
  mapping mutation keys to mutators.
- `TYPE_REGISTRY` in `game_mutation_service.py` is the runtime typed-command
  registry and has call sites at lines 161 and 242.
- `TypedMutator` is a typing assignment (`Callable` union), not an alias to a
  function.
- The historical `_ContractModel` typing candidate is absent.
- Pydantic field assignments, JSON assignments, class constants, and
  `__all__` are not counted as aliases.

## T-0.3: starting worktree ownership snapshot

The snapshot below predates creation of the two WP-0 outputs.

`git status --short`:

```text
 M .github/BACKLOG.json
 M docs/patterns/spec/cleanup-regression-linters.md
 M docs/requirements/LOG.md
?? docs/adr/0041-reconciled-code-habits-remediation.md
?? docs/specs/SPEC-0049-reconciled-code-habits-remediation.md
```

**Staged: none.**

| State | Name | WP-0 owner | Stop condition |
|---|---|---|---|
| unstaged | `.github/BACKLOG.json` | prior orchestration / REQ-0062 input | **STOP** before editing; WP-0 must preserve and never refresh generated backlog data |
| unstaged | `docs/patterns/spec/cleanup-regression-linters.md` | prior human acceptance of PAT-SPEC-001 | **STOP** before editing, as accepted policy |
| unstaged | `docs/requirements/LOG.md` | prior orchestration generated view | **STOP** before editing; use backlog tooling only outside WP-0 |
| untracked | `docs/adr/0041-reconciled-code-habits-remediation.md` | prior architecture work / accepted ADR-0041 | **STOP** before editing; consult as immutable decision input |
| untracked | `docs/specs/SPEC-0049-reconciled-code-habits-remediation.md` | prior spec work | **STOP** before editing; execute only the sliced WP |

WP-0 owns only `tests/test_code_habits_inventory.py` and this review. If a later
package's production file is already staged, unstaged, or untracked, it has no
assumed ownership: that package must **STOP** until the human assigns it or
confirms a clean merge plan. WP-0 created no staged files and did not modify any
of the five snapshot entries.

## T-0.4: assignment and alias classification

### True unused aliases

The six lowercase mutator names are function aliases and have zero live
`app/`/`tests/` callers; they are also absent from `__all__`:

| Location | Assignment |
|---|---|
| `character_mutations.py:118` | `damage_mutator = apply_damage` |
| `character_mutations.py:119` | `heal_mutator = apply_heal` |
| `character_mutations.py:120` | `temp_hp_mutator = apply_temp_hp` |
| `character_mutations.py:121` | `add_condition_mutator = apply_add_condition` |
| `character_mutations.py:122` | `remove_condition_mutator = apply_remove_condition` |
| `character_mutations.py:123` | `level_up_mutator = apply_level_up` |

Additional direct aliases with no observed alias-name caller:

| Location | Alias | Classification |
|---|---|---|
| `action_economy_service.py:151` | `prepare_whole_plan = prepare_plan` | true alias; unowned compatibility risk if external callers exist |
| `game_mutation_workflow.py:53` | `execute_workflow = execute` | true method alias; zero observed caller |
| `turn_plan_guide.py:76-78` | `guide = resolve = generate = plan` | true method aliases; zero observed alias callers |
| `turn_workflow_service.py:591` | `commit_turn = commit_draft` | true method alias; zero observed service-alias caller |

### Compatibility wrappers and runtime assignments

These are not counted as typing aliases, but remain uncertain compatibility
surfaces until caller ownership is resolved:

| Location | Candidate | Classification |
|---|---|---|
| `build_services.py:89-91` | `turn.draft_service`, `turn.draft`, `turn.turn_draft` all assigned `draft` | runtime attribute aliases; only `draft_service` is read by production code; external compatibility of the other two is uncertain |
| `turn_draft_service.py:168` | `update_turn` delegates to `update_draft` | delegating compatibility wrapper |
| `turn_draft_service.py:255` | `preview_turn` delegates to `preview` | delegating compatibility wrapper |
| `repos.py:1034` | `save_mutation_result` delegates to `commit_mutation` | store compatibility method |
| `repos.py:1065` | `list_mutation_audits` delegates to singular `list_mutation_audit` | store compatibility method |

`repos.py:432 cancel_turn_draft` is a real convenience operation that
specializes `_terminalize_turn_draft`; it is not classified as an inert alias.

## `getattr` and `callable(getattr(...))`

The exhaustive 86-file total is 118 `getattr` calls. Most are dynamic access to
validated model fields, JSON-ish dictionaries, registries, module metadata, or
iterator/stream cleanup. They are intentionally not a repository-wide ban
surface.

The consultant-named workflow surfaces contain 33 calls:

- 25 collaborator probes:
  `turn_workflow_service.py` 331, 403, 615, 308, 359, 487, 390, 638, 655, 627,
  721, 733, 765, 386; `turn_draft_service.py` 337, 338, 510, 517, 552, 81, 454,
  478; and `turn_workflow_display.py` 216, 220, 267.
- 8 model/error/data probes:
  `turn_workflow_service.py` 513, 520, 442, 446, 640, 629; and
  `turn_workflow_display.py` 240, 242.

All 9 `callable(getattr(...))` capability probes are:

| Location | Probe |
|---|---|
| `tools/attack.py:227` | `store.get_encounter` |
| `action_economy_service.py:109` | `self.store.get_character` |
| `turn_draft_service.py:81` | `self.plan_guide.plan` |
| `turn_plan_guide.py:36` | `self.inference.generate` |
| `turn_workflow_service.py:308` | `self.store.get_turn_draft` |
| `turn_workflow_service.py:386` | `self.store.get_encounter` |
| `turn_workflow_service.py:721` | `self.store.get_encounter` |
| `turn_workflow_service.py:733` | `self.store.get_encounter` |
| `turn_workflow_service.py:765` | `self.store.get_encounter` |

These are collaborator compatibility probes. In contrast, the 8 workflow
model/error/data probes and the validated field access elsewhere are not
collaborators. A later Protocol conversion must preserve this distinction.

## Broad exceptions and silent swallows

There are 47 broad handlers in the measured scope. Classification is:

| Behavior | Locations |
|---|---|
| pass-only, silent swallow (6) | `encounter_transitions.py:87,95`; `tool_service.py:331,337,346`; `turn_workflow_service.py:276` |
| log-only fail-soft handler (10) | `tools/rules.py:221,238`; `inference_service.py:383,403,427,633,708,731,887,917` |
| explicit handled/fallback/translation (31) | `client.py:64,88,112,199,223`; `query_expansion.py:23`; `tool_handler.py:90,93`; `tools/__init__.py:35,42,65`; `tools/attack.py:266`; `action_economy_service.py:430`; `encounter_service.py:158`; `game_mutation_workflow.py:122`; `inference_service.py:231,564,651,853,894`; `repos.py:172`; `tool_service.py:239`; `turn_draft_service.py:90,195,514,546`; `turn_plan_guide.py:51,58`; `turn_workflow_display.py:282,309`; `turn_workflow_service.py:398` |

The mutually exclusive totals are **6 pass-only + 10 log-only + 31 explicit
handled/fallback/translation handlers = 47**. The six `pass` handlers are the
only silent swallows. Log-only handlers are observable but still candidates
for a future intent-preserving review; explicit fallback and translation
handlers are not silent.

## `Any` collaborator candidates

`Any` in JSON/model payloads (for example `dict[str, Any]`) is data typing, not
automatically a collaborator. The 19 explicitly named collaborator parameters
at the consultant boundaries are:

| Boundary | Parameters and classification |
|---|---|
| `ActionEconomyService.__init__` | `store: Any`, `session_store: Any` — true collaborator boundary |
| `TurnDraftService.__init__` | `store`, `preview_collaborator`, `plan_guide`, `tool_service` — true collaborator boundary |
| `TurnDraftService.preview` | `collaborator: Any \| None` — true injectable compatibility collaborator |
| `TurnPlanGuide.__init__` | `inference: Any`; `rules_lookup: Callable[[str], Any] \| Any \| None` — true collaborator/lookup boundary |
| `TurnWorkflowService.__init__` | `world_store`, `action_economy`, `draft_service`, `plan_guide` — true service/store collaborators |
| `TurnWorkflowService.__init__` | `rng: Any \| None` — uncertain callable/state collaborator, not a JSON/model value |
| `turn_workflow_display.display_narration` | `tool_service`, `store`, `pipeline` — true collaborators |
| `turn_workflow_display.save_display_state` | `store` — true store collaborator |
| `turn_workflow_display.record_display_failure` | `store` — true store collaborator |

The 287 argument annotations that contain `Any` across the 86-file scope are
mostly payload/model/container annotations and are not all Protocol
candidates. `TypedMutator`, service registries, `Callable[..., Any]`, variadic
compatibility parameters, Pydantic extension fields, random inputs, and plain
JSON values are separately classified rather than relabelled as collaborators.

## Package stop decisions

- WP-0 is complete with evidence only; it makes no production change and does
  not select a cleanup implementation.
- Alias removal must first prove callers and required compatibility; uncertain
  external surfaces stop unresolved.
- No Ruff rule may be enabled from a repository count alone. A later package
  needs a named-scope failing test for the invariant.
- Protocol work is one concrete collaborator boundary per package, not a
  repository-wide `Any` conversion.
- Any dirty or newly overlapping production file is a **STOP** until ownership
  is assigned. This snapshot preserves all pre-existing dirty work.

## WP-10 closure inventory

Measured on **2026-12-10T11:26:40-05:00** after WP-1 through WP-10. The
counts are executable in `tests/test_code_habits_inventory.py` and
`tests/test_cleanup_surfaces.py`.

| Surface | WP-0 | WP-10 final |
|---|---:|---:|
| `getattr(...)` calls in the named 86-file inventory | 118 | 95 |
| `callable(getattr(...))` optional-collaboration probes | 9 | 5 |
| broad exception handlers in that inventory | 47 | 46 |
| pass-only silent broad handlers (`S110`) | 6 | 0 |
| log-only broad handlers | 10 | 16 |
| explicit handled/fallback/translation broad handlers | 31 | 30 |
| argument annotations containing `Any` | 287 | 275 |
| named collaborator `Any` boundaries | 19 | 7 |
| Ruff `BLE001` diagnostics in the gate scope | 36 | 30 |
| Ruff `ANN401` diagnostics in the gate scope | 150 | 150 |
| remaining module-level public compatibility aliases | not ratcheted | 26 |

Ruff now selects `S110` and `S112`; `S110`, `S112`, `B009`, and `B010` each
have zero isolated diagnostics. `BLE001` (30 diagnostics in 15 files) and
`ANN401` (150 diagnostics in 25 files) remain observation-only ratchets and
were not enabled or suppressed.

The six approved silent passes were closed as observable fail-soft boundaries:

- `encounter_transitions.py`: character and NPC recharge failures are logged
  with the participant id while turn advance remains fail-soft.
- `tool_service.py`: the three fallback context-logger failures are logged
  rather than hiding logging breakage.
- `turn_workflow_service.py`: failed optional world mining is logged with
  session and reply ids; committed turn success remains unchanged.

No named package alias remains. Exhaustive in-repo, test, and frontend symbol
searches permitted removal of `execute_workflow` and the
`TurnWorkflowService.commit_turn` alias while preserving canonical store
`commit_turn` calls. Registries, typing assignments, Pydantic/schema models,
and the store `commit_turn` protocol/implementation remain.

The 26 residual module-level aliases are exact-checked in
`test_residual_module_aliases_are_exact_and_compatibility_owned`. They are
legacy public exception/parser names, model/schema names, and service
compatibility exports, grouped in `turn_plan.py`, `action_economy.py`,
`mutations.py`, `turn_plan.py`, `action_economy_transitions.py`, and
`turn_draft_service.py`. They are outside the proven-dead package alias set and
remain to avoid an unsupported public compatibility break.

The 95 dynamic reads divide into 90 validated JSON/model/module/registry
accesses and five explicitly characterized optional collaboration probes:
one `attack` tool store probe and four `TurnWorkflowService` draft/encounter
probes. The latter preserve support for narrowed collaborators supplied through
legacy/test contexts; the authoritative `SessionStore` protocol remains.

The 46 broad handlers are retained only at characterized boundaries: 16 are
logged fail-soft handlers and 30 translate, fall back, re-raise, or otherwise
explicitly handle the boundary. The 7 remaining named collaborator `Any`
boundaries are compatibility injectors (`TurnDraftService` collaborators and
preview; workflow world store, RNG, and plan guide); the other 268 annotated
uses are payload/model/container or variadic compatibility typing, not
candidate collaborators.

One failure protocol remains mechanically checked by
`test_mutation_workflow_keeps_one_failure_protocol`: unexpected failures in
`GameMutationWorkflow.execute_attack` are logged and raised as one typed
`ToolError`; the handler has no alternate success return. Existing focused
tests also retain stale-commit and programmer-error `TurnWorkflowError`
evidence.

### WP-10 ownership and overlap closure

The WP-0 inputs `.github/BACKLOG.json`,
`docs/patterns/spec/cleanup-regression-linters.md`,
`docs/requirements/LOG.md`, ADR-0041, and SPEC-0049 were preserved. No
staged files existed at the snapshot and none were overwritten by WP-10. The
remaining dirty/untracked files are the accumulated WP-1 through WP-10 package
diffs assigned to this implementation, plus this review's own closure update.
WP-10 added no generated backlog data and changed no accepted pattern semantics.
