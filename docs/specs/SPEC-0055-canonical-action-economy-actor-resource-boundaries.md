---
id: SPEC-0055
requirement: REQ-0068
adr: ADR-0047
status: draft
date: 2026-12-11
---

# Canonical action-economy actor and resource boundaries

## 1. Requirement

[REQ-0068](../requirements/LOG.md#req-0068). Architecture decision:
[ADR-0047](../adr/0047-canonical-action-economy-actor-resource-boundaries.md)
(proposed).

- Resolve an action's actor from the named participant link: a linked
  participant uses the session `Character`; an unlinked participant uses that
  participant's `NPCProfile`, never a character-first fallback.
- Keep canonical character mechanics on existing `Character` submodels. Give
  `NPCProfile` typed equivalents, and remove duplicate mechanics from the
  persistent economy profile.
- Normalize legacy `economy_profile` dictionaries only at persistence/model
  boundaries; pure resolution consumes typed current models.
- Separate store/session preparation, copy-first pure plan execution, and
  atomic commit orchestration. Preserve API, receipt, session JSON, audit and
  transaction outcomes.
- Characterize compatibility before removing aliases or wrappers. Proposed
  PAT-ARCH-021 is refined, but neither it nor ADR-0047 is accepted by this spec.

## 2. Test Spec

Run tests offline with in-memory SQLite stores, copied Pydantic models and
scripted RNGs. Prefer observable mechanics, serialized documents, writes and
audits over private implementation assertions. Each package adds its tests
before its production edits, and the complete Python suite is the final gate.

### WP-1

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-1.1 | Inventory the named legacy/current actor, economy, alias and delegating-wrapper surfaces | A focused test records the current call and serialization surfaces, including `character_profile`, `npc`, module `preview`, service helper delegation and legacy `economy_profile`; no unrelated global restriction is added | `tests/test_action_economy_legacy.py`, `tests/test_action_economy_cleanup.py` |
| T-1.2 | Validate and round-trip representative legacy character and NPC `economy_profile` JSON | Spellcasting, proficiencies, check/save adjustments, combat speed and limited-use state reach their intended typed/current fields; the characterized session and receipt JSON remains equivalent | `tests/test_action_economy_legacy.py` |
| T-1.3 | Read and commit legacy documents through an in-memory `SqliteSessionStore` | Reads preserve the current public dict shape, writes use one validated representation, and a failed migration or commit leaves the store and audit unchanged | `tests/test_action_economy_store.py` |
| T-1.4 | Compare current successful move/check/save/spell/resource outcomes with legacy and canonical fixtures | For equivalent data, modifiers, speed, rolls, remaining uses, slots and failure messages are unchanged; inputs are not mutated | `tests/test_action_economy_legacy.py`, `tests/test_action_economy_resolutions.py`, `tests/test_action_economy_resources.py` |

### WP-2

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-2.1 | Prepare a session plan for an unlinked active NPC while the session also has a Character | Movement speed, check/save bonuses, spell slots and resource expenditure come only from the participant `NPCProfile`; the character is unchanged | `tests/test_action_economy_actor_resolution.py` |
| T-2.2 | Parameterize every mechanics path for linked and unlinked participants | Move, check, save, cast, resource use and turn recharge resolve exactly one actor matching `character_link`, with no character-first fallback | `tests/test_action_economy_actor_resolution.py`, `tests/test_action_economy_reset.py` |
| T-2.3 | Resolve a linked participant without a session Character, or an unlinked participant without a profile | Resolution fails closed with `ActionEconomyError`, performs no roll or write, and creates no audit row | `tests/test_action_economy_actor_resolution.py`, `tests/test_action_economy_store.py` |
| T-2.4 | Resolve an actor whose `plan.actor_id` is known but is not the active participant | Active-only paths retain the existing active-participant rejection; off-turn reaction behavior remains unchanged | `tests/test_action_economy_actor_resolution.py` |

### WP-3

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-3.1 | Construct equivalent Character and NPC mechanics from canonical models | Ability/progression/proficiency/skill/spellcasting/combat data are typed, produce equal modifiers and do not require legacy dictionaries | `tests/test_action_economy_models.py`, `tests/test_action_economy_resolutions.py` |
| T-3.2 | Validate a `PersistentResourceState` containing feature and inventory charges for each actor kind | Invalid remaining/maximum/recharge values fail validation; valid spend and recharge are copy-first and cannot exceed the maximum | `tests/test_action_economy_resources.py`, `tests/test_action_economy_models.py` |
| T-3.3 | Migrate all supported legacy `economy_profile` resource spellings at the boundary | Integer, current/remaining and feature-use forms become the typed resource model; model dump/portable/session projections retain the characterized JSON contract | `tests/test_action_economy_legacy.py`, `tests/test_action_economy_resources.py` |
| T-3.4 | Inspect the named model/resolution surfaces for duplicate ownership | Spellcasting, proficiencies, checks/saves, combat stats and resources each have one typed current owner; pure resolvers no longer branch over competing current/legacy shapes | `tests/test_action_economy_cleanup.py` |

### WP-4

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-4.1 | Execute a typed plan on copied encounter and actor models with a scripted RNG | Result budgets, resolutions, character/NPC state and pending effects match current behavior while every input remains byte-for-byte unchanged | `tests/test_action_economy_executor.py`, `tests/test_action_economy_transitions.py` |
| T-4.2 | Exercise an unknown definition, illegal order, exhausted resource and missing actor in the pure executor | It raises the existing typed `ActionEconomyError` without store access, RNG use after static failure, mutation or audit | `tests/test_action_economy_executor.py` |
| T-4.3 | Execute compound movement/check/save/cast/resource/end-turn plans for linked and unlinked actors | Resolutions are ordered and copy-first; only the resolved actor changes; end-turn effects use that actor's typed resource state | `tests/test_action_economy_executor.py`, `tests/test_action_economy_reset.py` |
| T-4.4 | Inspect executor imports and call it without `ActionEconomyService` or a store | The typed execution module performs no repository, transport, service-locator or `Any`-shaped persistence work and is directly callable | `tests/test_action_economy_executor.py`, `tests/test_patterns.py` |

### WP-5

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-5.1 | Prepare preview from a real session, execute the resulting typed plan, then commit a successful plan | Preparation reads once, preview/pure execution has no additional store access, and one atomic commit preserves encounter, character/NPC, receipt and audit behavior | `tests/test_action_economy_store.py`, `tests/test_turn_workflow_service.py` |
| T-5.2 | Fail preview, pending damage, or final persistence | No partial encounter/character/NPC state or audit is visible; the observable error mapping remains unchanged | `tests/test_action_economy_store.py`, `tests/test_action_economy_attack.py` |
| T-5.3 | Commit unlinked NPC move/check/save/spell/resource/end-turn plans | NPC changes are embedded back into its participant atomically; the session Character and unrelated participants remain unchanged | `tests/test_action_economy_actor_resolution.py`, `tests/test_action_economy_store.py` |
| T-5.4 | Scan the characterized cleanup inventory and run the full Python suite | Only proven-safe aliases/wrappers are removed, all retained compatibility is named and tested, and every current Python test passes | `tests/test_action_economy_cleanup.py`, `tests/test_action_economy_service.py`, `pytest` |

## 3. Work Packages

### WP-1: Characterize compatibility and legacy migration boundaries
- **Code-writer:** Python Developer
- **Files:** `tests/test_action_economy_legacy.py`,
  `tests/test_action_economy_cleanup.py`, `tests/test_action_economy_store.py`,
  `tests/test_action_economy_resolutions.py`, `tests/test_action_economy_resources.py`,
  `app/models/action_economy.py`, `app/models/character/character.py`,
  `app/models/encounter.py`, `app/services/repo_helpers.py`.
- **Inputs:** Current public/session shapes include Character `economy_profile`,
  participant `npc_profile`, mutable dict resource entries and the named
  aliases/wrappers in `ActionEconomyService`. Existing action-economy suites and
  the in-memory store are the behavioral baseline; no production contract is
  changed before characterization.
- **Outputs:** Focused legacy fixtures, a named-surface cleanup inventory and
  test-first boundary decoders/projections for Character and NPC documents.
  Equivalent legacy and current documents retain the characterized externally
  visible JSON, while migration logic is confined to model/store preparation
  boundaries and not copied into resolvers.
- **Acceptance criteria:** T-1.1–T-1.4 pass. Persistence failures are atomic.
  Unknown required actor data is not silently defaulted into valid mechanics.
  Existing API/receipt/session JSON and successful resolution outcomes remain
  unchanged. Characterization records any compatibility surface as unsafe for
  removal rather than guessing.
- **Patterns used/created:** PAT-SPEC-001 and PAT-ARCH-008 applied; proposed
  PAT-ARCH-021/026 applied; none created.

### WP-2: Resolve one participant-owned actor
- **Code-writer:** Python Developer
- **Files:** `tests/test_action_economy_actor_resolution.py`,
  `tests/test_action_economy_reset.py`, `tests/test_action_economy_store.py`,
  `app/models/action_economy.py`, `app/models/encounter.py`,
  `app/services/action_economy_service.py`,
  `app/services/action_economy_effects.py`,
  `app/services/action_economy_resolutions.py`,
  `app/services/encounter_transitions.py`.
- **Inputs:** Encounter participants already carry `character_link` and
  `npc_profile`; the session store may supply one Character. Prepared models
  have already passed the compatibility boundary. An actor reference identifies
  one participant by `plan.actor_id`; failed ownership resolution is represented
  by `ActionEconomyError`.
- **Outputs:** One explicit typed actor-resolution path used for movement
  initialization, checks, saves, spells, resource use and turn recharge. It
  selects `Character` only for `character_link=True`; otherwise it selects the
  exact participant `NPCProfile`; it never accepts both and never falls back.
  Linked-without-character and unlinked-without-profile fail closed.
- **Acceptance criteria:** T-2.1–T-2.4 pass. An unlinked NPC action cannot read,
  mutate or recharge the session Character. A missing actor or source rolls
  nothing, writes nothing and creates no audit. Existing off-turn reaction and
  active-actor rules remain intact.
- **Patterns used/created:** Proposed PAT-ARCH-021 and PAT-ARCH-026 applied;
  PAT-SPEC-001 protects cleanup; none created.

### WP-3: Canonicalize typed actor mechanics and persistent resources
- **Code-writer:** Python Developer
- **Files:** `tests/test_action_economy_models.py`,
  `tests/test_action_economy_cleanup.py`, `tests/test_action_economy_resources.py`,
  `tests/test_action_economy_legacy.py`, `tests/test_action_economy_resolutions.py`,
  `app/models/action_economy.py`, `app/models/character/character.py`,
  `app/models/encounter.py`, `app/intelligence/character_mods.py`,
  `app/services/action_economy_resolutions.py`.
- **Inputs:** `Character` already owns `abilities`, `progression`,
  `proficiencies`, `skills` and `spellcasting`; legacy decoding and explicit actor
  selection are available. Supported old resource forms are exactly those
  characterized by the focused legacy fixtures. Current session/portable field
  values remain observable compatibility contracts.
- **Outputs:** `NPCProfile` composes typed equivalents needed by mechanics;
  canonical Character mechanics stay on their Character submodels. One explicit
  `PersistentResourceState` owns typed limited-use feature and inventory-charge
  state for both actors. `PersistentEconomyProfile` no longer duplicates
  mechanics. Legacy `economy_profile` data is converted/projection-mapped only at
  the boundary, and typed spend/recharge operates on the one resource model.
- **Acceptance criteria:** T-3.1–T-3.4 pass. Resource counts never become
  negative or exceed maxima. Spell, check, save and resource results are
  equivalent for equivalent canonical and legacy documents. No pure resolver
  contains a legacy/current dictionary decision tree or a character-first
  selection fallback.
- **Patterns used/created:** Proposed PAT-ARCH-021/026 applied; PAT-SPEC-001
  applied to duplicate ownership; none created.

### WP-4: Extract pure typed plan execution
- **Code-writer:** Python Developer
- **Files:** `tests/test_action_economy_executor.py`,
  `tests/test_action_economy_transitions.py`, `tests/test_action_economy_reset.py`,
  `tests/test_patterns.py`, `app/services/action_economy_executor.py` (new),
  `app/services/action_economy_service.py`,
  `app/services/action_economy_resolutions.py`,
  `app/services/action_economy_effects.py`.
- **Inputs:** The domain models expose typed `EncounterState`, `Character`,
  `NPCProfile`, one resolved-actor type, typed resources and validated
  `ActionEconomyPlan`/step models. Pure executor inputs are copied current models;
  an injected RNG is the only nondeterministic collaborator.
- **Outputs:** A pure typed plan executor owns plan-order validation, step
  transitions, resolution, pending-effect preparation and end-turn transitions.
  It returns copied encounter/actor/result models and never imports a SessionStore,
  repository, transport, service locator or persistence helper. Service methods
  delegate to this executor but retain their current observable signatures during
  this package.
- **Acceptance criteria:** T-4.1–T-4.4 pass. Every executor failure leaves every
  input unchanged. Static failures occur before RNG use; ordered successful
  outcomes, roll metadata, receipt-ready steps, actor resource changes and
  turn-reset effects match the current behavior. The executor is callable
  without constructing a service or store.
- **Patterns used/created:** Proposed PAT-ARCH-021/023/026 applied;
  PAT-SPEC-001 applied to purity; none created.

### WP-5: Separate session orchestration and safely simplify compatibility
- **Code-writer:** Python Developer
- **Files:** `tests/test_action_economy_service.py`,
  `tests/test_action_economy_store.py`, `tests/test_action_economy_attack.py`,
  `tests/test_action_economy_actor_resolution.py`,
  `tests/test_action_economy_cleanup.py`, `tests/test_turn_workflow_service.py`,
  `app/services/action_economy_service.py`, `app/services/action_economy_executor.py`,
  `app/services/turn_workflow_service.py`, `app/type_defs.py`.
- **Inputs:** The pure typed executor is independently callable and returns
  copied results. The cleanup inventory proves current callers and externally
  observed uses of `character_profile`, `npc`, module-level `preview`,
  `**kwargs` forms and delegating helpers. Existing `commit_mutation` atomicity,
  source validation and workflow receipt behavior are the commit baseline.
- **Outputs:** `ActionEconomyService` has distinct session-preparation, pure
  preview/resolution delegation and commit methods. Preparation resolves the
  actor and initializes copies; commit applies audited effects and calls the
  existing atomic transaction once. Remove only aliases, duplicate wrappers and
  delegating methods proven unused and non-external by the characterization;
  retain and explicitly test any compatibility surface whose removal is unsafe.
- **Acceptance criteria:** T-5.1–T-5.4 pass. Preview performs no writes and commit
  performs exactly one transaction/audit. Pending-effect, disk-failure and
  rollback behavior remains atomic. Unlinked NPC commits persist only that
  participant's updated profile. Workflow/API/receipt/session JSON remains
  unchanged, no wrapper re-enters a store from pure execution, and the full
  Python suite passes.
- **Patterns used/created:** PAT-ARCH-018/022 and proposed PAT-ARCH-020/021/026
  applied; PAT-SPEC-001 governs safe removals; none created.

## 4. Other Details (at most ten lines)
- **Risks:** Legacy fixture gaps could miss an allowed economy dictionary; actor
  identity bugs can spend the right budget on the wrong profile; over-removal
  of a compatibility alias could break a tool caller.
- **Rollback plan:** Revert one package at a time. Keep the pre-existing JSON
  projection and atomic store transaction intact while restoring only the
  package's new typed boundary or executor delegation.
- **Patterns applied/created:** PAT-SPEC-001, PAT-ARCH-008/018/022 and proposed
  PAT-ARCH-020/021/023/026; no pattern created or status changed.
- **Non-goals:** Production-code changes in this workflow, API/receipt redesign,
  new rules content, schema normalization into relational tables, narration,
  frontend work, production hardening or unrelated cleanup.
