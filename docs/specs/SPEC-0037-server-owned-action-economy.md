---
id: SPEC-0037
requirement: REQ-0049
adr: ADR-0031
status: draft
date: 2026-12-05
---

# Server-owned action economy and turn rules

## 1. Requirement

[REQ-0049](../requirements/LOG.md#req-0049). ADR:
[ADR-0031](../adr/0031-server-owned-action-economy.md) (proposed); coordination:
[ADR-0030](../adr/0030-player-turn-workflow-orchestrator.md) and
[SPEC-0036](./SPEC-0036-player-turn-workflow-orchestrator.md).

- The encounter owns transient movement/action/bonus-action/reaction state and
  ordered plan progress; persistent player resources stay on `Character`, while
  unlinked participants own only their NPC resources.
- `ActionEconomyService` owns legality under [PAT-ARCH-021](../patterns/architecture/PAT-ARCH-021-server-owned-action-economy.md),
  behind [PAT-ARCH-020](../patterns/architecture/PAT-ARCH-020-player-turn-workflow.md);
  `TurnWorkflowService` dispatches but never adjudicates an economy.
- Server-only 5.5e definitions under PAT-ARCH-006 supply costs/resets. Clients
  cannot submit costs, modifiers, rolls, remaining budgets or reset state; absent
  metadata fails closed.
- Each mechanical step atomically commits economy, effects and audit through
  PAT-ARCH-018. A later runtime rejection reports prior completed steps without
  inventing a rollback.
- Existing roll/attack math is reused with deferred attack commit. Raw no-effect
  `/roll` stays a utility; reactions may be spent off-turn and reset on their
  owner's next turn.

## 2. Test Spec

Tests are offline and test-first, using copied Pydantic documents, in-memory
SQLite and a scripted RNG. Each package keeps legacy coverage green and runs
`tests/test_patterns.py`; rejection tests prove no I/O/RNG or no coupled partial write.

### WP-1

| ID | Exercises | Expected observable outcome | Target |
|---|---|---|---|
| T-1.1 | Closed plan-step union | Move/action/bonus/reaction/check/save/cast/resource/end-turn validate; extras, nulls and client cost/modifier/roll/remaining fields do not | `tests/test_action_economy_contract.py` |
| T-1.2 | Ordered plan bounds and identity | One-to-20 steps preserve order; empty/oversized, mixed ruleset or duplicate end-turn fails | `tests/test_action_economy_contract.py` |
| T-1.3 | Canonical definitions | Every 5.5e definition, activation/resource cost and compound effect validates once with no CI entry dropped | `tests/test_action_economy_reference.py` |
| T-1.4 | Missing/bad lookup | The in-memory index rejects an unknown/unavailable definition without training fallback or opening JSON | `tests/test_action_economy_reference.py` |

### WP-2

| ID | Exercises | Expected observable outcome | Target |
|---|---|---|---|
| T-2.1 | Legacy documents | Pre-feature character/encounter JSON receives safe 5.5e/default fields and round-trips old values unchanged | `tests/test_action_economy_legacy.py` |
| T-2.2 | Transient participant state | Per-mode movement, finite action/bonus/reaction and plan progress exactly cover participants and never go negative | `tests/test_action_economy_models.py` |
| T-2.3 | Persistent/NPC resources | Spell slots, features/charges, checks/saves and speeds belong only to character or its unlinked participant | `tests/test_action_economy_models.py` |
| T-2.4 | Ownership/input boundaries | Linked resource duplication is rejected, structural encounter input cannot set economy fields, and reads are independent copies | `tests/test_action_economy_legacy.py`, `tests/test_encounter_api.py` |

### WP-3

| ID | Exercises | Expected observable outcome | Target |
|---|---|---|---|
| T-3.1 | Ordered move/action/bonus preview | Preview spends only server-derived costs in order and returns copied/immutable state | `tests/test_action_economy_transitions.py` |
| T-3.2 | Budget/actor violations | Overrun, second ordinary action, wrong actor or wrong ruleset rejects before resolver/RNG/store | `tests/test_action_economy_transitions.py` |
| T-3.3 | Compound definition | Server-declared sub-effects execute once in fixed order; count/order cannot be supplied by client | `tests/test_action_economy_transitions.py` |
| T-3.4 | Reaction use | One non-active reaction is legal; reuse rejects while unrelated actors remain legal | `tests/test_action_economy_transitions.py` |
| T-3.5 | Plan termination/metadata | End-turn is last; unknown ids and any missing definition fail closed and cannot be copied from client state | `tests/test_action_economy_transitions.py` |

### WP-4

| ID | Exercises | Expected observable outcome | Target |
|---|---|---|---|
| T-4.1 | Checks and saves | Server ability/proficiency/expertise, DC and advantage/disadvantage produce deterministic roll metadata/success | `tests/test_action_economy_resolutions.py` |
| T-4.2 | Player/NPC check source | Linked checks read character; unlinked checks read participant; neither source mutates | `tests/test_action_economy_resolutions.py` |
| T-4.3 | Spell eligibility/resources | Known/prepared spell spends its defined slot once (or no slot for cantrip); invalid/insufficient spell spends nothing | `tests/test_action_economy_resources.py` |
| T-4.4 | Other resources | Registered feature/item/participant charge spends once; exhausted/unregistered use rejects atomically in memory | `tests/test_action_economy_resources.py` |
| T-4.5 | Recharge | Turn/dawn/short-rest/long-rest restores only matching resources and never exceeds maxima | `tests/test_action_economy_resources.py` |

### WP-5

| ID | Exercises | Expected observable outcome | Target |
|---|---|---|---|
| T-5.1 | Prepared outcome commit | Copied character/participant effect, encounter economy and one bounded audit commit together | `tests/test_action_economy_store.py`, `tests/test_mutation_store.py` |
| T-5.2 | Commit rollback | Stale/foreign/invalid data or injected SQLite failure changes neither state/resources/audit | `tests/test_action_economy_store.py` |
| T-5.3 | Turn reset | Next actor resets movement/action/bonus; only that actor's reaction resets on starting its own turn | `tests/test_action_economy_reset.py`, `tests/test_encounter_service.py` |
| T-5.4 | End-turn/legacy state | Valid end-turn advances and initializes legacy state once; stale/repeated progress cannot advance twice | `tests/test_action_economy_reset.py` |
| T-5.5 | Mutation compatibility | `GameMutationService.mutate` prepares then commits one typed command with its existing public behavior | `tests/test_game_mutation_service.py` |

### WP-6

| ID | Exercises | Expected observable outcome | Target |
|---|---|---|---|
| T-6.1 | Deferred attack | Attack/damage rolls run once, return a pending effect, and write nothing before one economy/mutation/audit commit | `tests/test_attack_tool.py`, `tests/test_action_economy_attack.py` |
| T-6.2 | Illegal attack | Missing definition, exhausted action or stale/foreign target prevents RNG and writes | `tests/test_action_economy_attack.py` |
| T-6.3 | Direct combat `/attack` | Server creates a one-step plan; tool cannot write and client context cannot forge validated context | `tests/test_mutation_workflow.py`, `tests/test_tool_service.py` |
| T-6.4 | Post-roll failure | Prepare/commit failure changes no economy/target state and emits no success/audit id | `tests/test_action_economy_attack.py` |
| T-6.5 | Utilities | Raw `/roll` and no-effect attack roll consume no economy/audit and need no encounter | `tests/test_roll.py`, `tests/test_attack_tool.py` |

### WP-7

| ID | Exercises | Expected observable outcome | Target |
|---|---|---|---|
| T-7.1 | REQ-0047 compatibility | Dialogue/raw-roll stays valid; legacy combat attack becomes a server-built one-action plan | `tests/test_turn_workflow_classification.py`, `tests/test_turn_workflow_service.py` |
| T-7.2 | `/turn` plan boundary | Bounded closed plans validate, extras/unknowns are 422, and no parallel public economy route exists | `tests/test_turn_api.py`, `tests/test_openapi.py` |
| T-7.3 | Static no-bypass | Any static illegality reaches no tool, narration, advance, message, RNG, economy or audit | `tests/test_turn_workflow_service.py` |
| T-7.4 | Ordered execution | Compound/multi-step plan dispatches each exact validated step in order and returns outcomes/remaining state | `tests/test_turn_workflow_service.py` |
| T-7.5 | Dynamic partial failure | Earlier commits remain, later tools stop, narration is withheld, and partial result names completed/rejected ids/state | `tests/test_turn_workflow_service.py`, `tests/test_turn_api.py` |
| T-7.6 | Narration/wiring | Narration follows full success; message kind/mining stays intact; real services expose economy and turn services | `tests/test_turn_workflow_service.py`, `tests/test_turn_api.py` |

## 3. Work Packages

### WP-1: Definition catalog and closed plan contract

- **Files:** `app/reference/action_economy.py`, `app/reference/action_economy.json`,
  `app/schemas/action_economy.py`, `tests/test_action_economy_contract.py`,
  `tests/test_action_economy_reference.py` (all new).
- **Dependencies:** none within this spec; package execution is approval-gated
  after REQ-0047/SPEC-0036 delivery.
- **Inputs:** Pydantic v2 extra-forbidding models, `app/reference/loader.py` and
  PAT-ARCH-006. Define only immutable server vocabulary for movement and the
  nine required step kinds; clients cannot select costs, results or resets.
- **Outputs:** frozen/versioned 5.5e definition models plus JSON data for activation,
  resource costs, resolver and ordered compound effects. `ActionEconomyPlan` is a
  bounded discriminated union with 1–20 ordered steps and actor/ruleset identity.
  A pure lookup index raises on unknown/unavailable ids.
  Bounded scenario DC/adjudication fields are allowed; computed bonuses/outcomes
  are internal. Every accepted action/spell/resource id has one definition.
- **Acceptance criteria:** Its Test Spec subsection passes; runtime catalog
  loading uses `load_entries`, unknown ids fail closed, and services/tools do not
  open JSON. No route, persisted state or executor is added.
- **Patterns used/created:** PAT-ARCH-005/006 applied; no pattern created.

### WP-2: Backward-compatible economy state models

- **Files:** `app/models/action_economy.py` (new), `app/models/encounter.py`,
  `app/models/character/character.py`, `app/models/character/__init__.py`,
  `app/schemas/v1.py`, `tests/test_action_economy_models.py` and
  `tests/test_action_economy_legacy.py` (new), `tests/test_encounter_api.py`.
- **Dependencies:** WP-1 ids/plan vocabulary.
- **Inputs:** current `Character`, `CombatParticipant`, `EncounterState`,
  detached `CharacterProgression`, `SpellcastingProfile`,
  `CharacterProficiencies`, `CharacterSkills`, inventory charge models and
  WP-1 identifiers.
- **Outputs:** copied models for per-mode movement, finite action/bonus/reaction
  counts and plan progress. `EncounterState` owns ruleset/transient actor state;
  `Character` composes persistent spell/feature/proficiency/check-save/resource
  profiles. Only unlinked NPCs carry an NPC profile. Legacy fields all default.
  Structural encounter input rejects economy-state overrides.
- **Acceptance criteria:** Its Test Spec subsection passes; old documents round-trip,
  linked/NPC resource ownership cannot overlap, and additive JSON needs no SQL
  migration. No execution or I/O is added.
- **Patterns used/created:** PAT-ARCH-002/005/018 applied; no pattern created.

### WP-3: Pure plan preflight and budget transitions

- **Files:** `app/services/action_economy_service.py`,
  `app/services/action_economy_transitions.py`,
  `tests/test_action_economy_transitions.py` (new).
- **Dependencies:** WP-1 definitions/plan and WP-2 state models.
- **Inputs:** immutable WP-1 definitions, copied validated encounter and
  character/NPC profile. This package has no store, RNG or tool dependency.
- **Outputs:** `preview` returns copied preview plus ordered resolved steps with
  server-derived activation, movement/resource cost and compound sub-effects.
  Pure transitions spend active-actor movement/action/bonus in order, permit only
  reaction off-turn, require end-turn last and reject unknown/overused state
  without source mutation. Server grants exist only in definitions.
- **Acceptance criteria:** Its Test Spec subsection passes; static illegality is
  complete before any later resolver/randomizer/writer can run.
- **Patterns used/created:** PAT-ARCH-020/021 and PAT-ARCH-018 copy discipline
  applied; no pattern created.

### WP-4: Checks, saves, spells and resource resolution

- **Files:** `app/services/action_economy_resolutions.py` (new),
  `app/services/action_economy_service.py`, `app/intelligence/character_mods.py`,
  `tests/test_action_economy_resolutions.py` and
  `tests/test_action_economy_resources.py` (new).
- **Dependencies:** WP-3 resolved steps/copies.
- **Inputs:** WP-2 persistent profiles, existing skill/save/spell/progression/
  inventory APIs and `roll.evaluate(expr, rng)` with injected RNG.
- **Outputs:** copy-first resolvers compute checks/saves from server modifiers,
  verify DC/advantage, validate known/prepared spell and spend its defined slot,
  spend registered feature/item/NPC charge, and return typed roll/effect metadata.
  Named `turn`/`dawn`/short-rest/long-rest recharge operates on copies; no store
  commit occurs and missing metadata never reaches inference.
- **Acceptance criteria:** Its Test Spec subsection passes; rejected resolution
  leaves inputs unchanged, consumes RNG only after profile/syntax validation, and
  never writes.
- **Patterns used/created:** PAT-ARCH-004/006 and PAT-CODE-001 applied; no pattern created.

### WP-5: Atomic step commit and turn reset

- **Files:** `app/services/action_economy_service.py`,
  `app/services/game_mutation_service.py`, `app/services/encounter_service.py`,
  `app/services/encounter_transitions.py`, `app/services/repos.py`,
  `app/type_defs.py`, `tests/test_action_economy_store.py` and
  `tests/test_action_economy_reset.py` (new), `tests/test_game_mutation_service.py`,
  `tests/test_encounter_service.py`, `tests/test_mutation_store.py`.
- **Dependencies:** WP-4 copied resolutions and WP-2 models.
- **Inputs:** `SessionStore.commit_mutation`, typed `GameMutationService` registry
  and current structural `EncounterService.advance`. Audit identity is server
  context only.
- **Outputs:** `GameMutationService.prepare` returns a revalidated copied outcome
  without writing; existing `mutate` prepares then commits once.
  `ActionEconomyService.commit_step` joins prepared outcome and economy transition
  in one `commit_mutation`. Encounter advance delegates reset: next actor receives
  movement/action/bonus; only that owner receives reaction reset; matching turn
  resources recharge. Missing legacy actor state is initialized in the copy.
- **Acceptance criteria:** Its Test Spec subsection passes; stale/invalid/foreign/
  SQLite failures roll back state, resource and audit; no router/tool raw store path
  exists and failed steps cannot spend twice.
- **Patterns used/created:** PAT-ARCH-001/002/008/018 applied; no pattern created.

### WP-6: Deferred attack and direct-tool no-bypass

- **Files:** `app/intelligence/tools/attack.py`,
  `app/services/action_economy_service.py`,
  `app/services/game_mutation_workflow.py`, `app/services/tool_service.py`,
  `app/services/build_services.py`, `tests/test_action_economy_attack.py` (new),
  `tests/test_attack_tool.py`, `tests/test_mutation_workflow.py`,
  `tests/test_tool_service.py`.
- **Dependencies:** WP-5 atomic commit and mutation prepare.
- **Inputs:** existing attack parser/weapon catalog/dice math, protected
  ToolService context, `DamageCommand`, registered action-economy service and
  catalog attack id.
- **Outputs:** side-effect-free attack resolver under the existing tool contract.
  Combat attack yields a typed pending effect, never writes through tool/workflow,
  and is committed by `ActionEconomyService` with the prevalidated step, economy
  and audit. Direct combat `/attack` obtains a one-step server plan; raw `/roll`
  and no-effect attack stay utilities. Server validated-step/session/target/source
  context is protected from clients.
- **Acceptance criteria:** Its Test Spec subsection passes; tools never write,
  context cannot be forged, post-roll failure changes nothing, and attack math is
  not duplicated.
- **Patterns used/created:** PAT-ARCH-004/018 and proposed PAT-ARCH-021 applied;
  no pattern created.

### WP-7: TurnWorkflow plan integration and API

- **Files:** `app/schemas/turn.py`, `app/services/turn_workflow_service.py`,
  `app/services/build_services.py`, `app/deps.py`, `app/api/v1/turn.py`,
  `tests/test_turn_workflow_classification.py`,
  `tests/test_turn_workflow_service.py`, `tests/test_turn_api.py`,
  `tests/test_openapi.py`, `docs/api/openapi.json`.
- **Dependencies:** WP-1–WP-6; REQ-0047/ADR-0030/SPEC-0036 accepted and delivered.
- **Inputs:** delivered declaration/workflow and sole `/turn` route, WP-1 plan,
  WP-3 preview, WP-5 commit/reset and WP-6 deferred resolver. Dialogue/free-chat,
  narration, mining and legacy raw roll are fixed compatibility constraints.
- **Outputs:** closed `TurnActionReq` variants retain legacy `tool/args` and add an
  ordered plan; legacy combat attack becomes one server plan. Workflow preflights
  all steps, then commits/dispatches them in order before the next resolver;
  narration runs only after complete success. Runtime failure after a commit
  returns a typed partial result with completed/rejected ids and remaining state,
  no rollback and no later dispatch. `/turn` remains the only public plan endpoint;
  build/deps expose the service to workflow and protected tools.
- **Acceptance criteria:** Its Test Spec subsection passes; PAT-ARCH-005
  422/409/400 contracts/OpenAPI are current, static invalidity cannot reach
  tools/RNG/messages, and valid responses contain ordered outcomes plus copied
  remaining encounter state. Free chat, raw roll, `meta.kind` and mining remain
  unchanged. No frontend/transport is added.
- **Patterns used/created:** PAT-ARCH-020 integration, proposed PAT-ARCH-021,
  PAT-ARCH-003/004/005/012/013/018 and PAT-CODE-001 applied; no pattern created.

## 4. Other Details (at most ten lines)
- **Risks:** incomplete curated definitions can narrow rules; CI validates data and missing runtime ids fail closed.
- **Risks:** deferred attack can drift; WP-6 retains one resolver and one transaction boundary.
- **Rollback:** disable plan/economy wiring and remove services; additive JSON defaults retain legacy readability after rollback.
- **Patterns applied:** PAT-ARCH-001/002/003/004/005/006/008/013/018 and PAT-CODE-001.
- **Proposed pattern:** PAT-ARCH-021 remains unaccepted; PAT-ARCH-020 is the REQ-0047 prerequisite and no status is changed here.
- **Patterns created:** none; PAT-ARCH-021 already records the aggregate design.
- **Approval gate:** ADR-0031 and PAT-ARCH-021 remain proposed; start WP-1 only after REQ-0047/SPEC-0036 and package approval.
- **Non-goals:** frontend builders, grid/position/line-of-sight, a new LLM entry point, exhaustive spell-effect narration, homebrew editing or production concurrency/identity.
