---
id: SPEC-0060
requirement: REQ-0072
adr: ADR-0050
status: draft
date: 2026-12-11
---

# Strict canonical action-economy cutover

## 1. Requirement

[REQ-0072](../requirements/LOG.md#req-0072). Governing architecture:
[ADR-0050](../adr/0050-action-economy-compatibility-removal.md), proposed.

- One typed action-economy shape is valid in-process, at the API and in
  persisted session JSON; old shapes are rejected, not decoded.
- Preserve actor ownership, ordered mechanics, copy-first execution, end-turn
  recharge and atomic encounter/character/audit commit behavior.
- Remove compatibility modules, projections, serializers, aliases, wrapper
  calls, equality/index adapters and dual model fields instead of retaining
  deprecation paths.
- `Character` owns its typed profile submodels and `NPCProfile` composes the
  same needed mechanics; both use `PersistentResourceState`.
- **Signoff gate:** ADR-0050 requires explicit human acceptance before any
  production work package starts. This specification stage changes no
  production implementation.

## 2. Test Spec

Tests run through the local Python venv. Inventory/structural guards precede
edits; behavior tests use typed copied models; API/store tests prove strict
boundary rejection. Cleanup checks stay limited to named surfaces.

### WP-1

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-1.1 | Inventory exports, compatibility members, constructors, callers and fixtures | Every current compatibility surface has one named owner, target replacement and caller/test set; no known surface is omitted | `tests/test_action_economy_compat_cutover.py` |
| T-1.2 | Characterize canonical mechanics | Typed spell/resource mutation, checks/saves, copy-first behavior and commit audit values have baseline assertions without compatibility inputs | `tests/test_action_economy_resources.py`, `tests/test_action_economy_resolutions.py`, `tests/test_action_economy_store.py` |
| T-1.3 | Assert the production-edit guard | The inventory package contains test-only changes and records the blocked design signoff; it does not remove or rewrite runtime surfaces | `tests/test_action_economy_compat_cutover.py` |

### WP-2

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-2.1 | Validate canonical Character/NPC/resource documents | Typed `PersistentResourceState`, `SpellcastingProfile`, proficiency and skill values validate and round-trip with only canonical field names | `tests/test_action_economy_models.py`, `tests/test_action_economy_package.py`, `tests/test_action_economy_resources.py` |
| T-2.2 | Submit removed spell/resource/profile shapes | Integers, `{current,max,uses_remaining,max_uses}`, `slots_current/max`, `known_spells/prepared_spells`, `checks_and_saves`, legacy proficiency dictionaries and `economy_profile` participant input raise validation errors | `tests/test_action_economy_resources.py`, `tests/test_action_economy_legacy.py` |
| T-2.3 | Inspect canonical model ownership | `legacy.py`, legacy projections/serializers, private compatibility state, resource item/index or integer equality behavior and transient/profile convenience aliases are absent; exports are exact | `tests/test_action_economy_package.py`, `tests/test_action_economy_cleanup.py`, `tests/test_patterns.py` |
| T-2.4 | Exercise canonical spend/recharge/slot mutation | Successful and failing operations preserve bounds, copy inputs and recharge according to the current triggers | `tests/test_action_economy_resources.py` |

### WP-3

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-3.1 | Call service/executor with canonical actor arguments | `prepare_plan`, `preview`, `prepare_commit` and executor paths accept only explicit typed `Character`/`NPCProfile` values and preserve outputs | `tests/test_action_economy_service.py`, `tests/test_action_economy_executor.py` |
| T-3.2 | Call removed service aliases/wrapper | `character_profile`, `npc`, `session_store` call aliases and the module-level action-economy preview function are absent or raise on ordinary Python argument binding; no forwarding shim exists | `tests/test_action_economy_cleanup.py`, `tests/test_patterns.py` |
| T-3.3 | Resolve and transition canonical actors | Ownership, walk speed, checks, saves, spells, resources, advancement and recharge preserve mechanics without projected profile branches | `tests/test_action_economy_actor_resolution.py`, `tests/test_action_economy_resolutions.py`, `tests/test_action_economy_reset.py`, `tests/test_action_economy_transitions.py` |
| T-3.4 | Run turn/tool workflow integrations | `/attack`, standalone commit and draft commit use the explicit service methods, copy state and retain atomic character/encounter/audit effects | `tests/test_action_economy_attack.py`, `tests/test_turn_workflow_service.py`, `tests/test_turn_commit_workflow.py` |

### WP-4

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-4.1 | POST canonical session character/encounter forms | Canonical documents are accepted and stored apart from documented defaults; old spellings return 422/400 as applicable | `tests/test_session_character_api.py`, `tests/test_encounter_api.py` |
| T-4.2 | Store/read/commit canonical documents | Create, read, update and atomic commit validate and persist the same strict JSON shape; an invalid old shape leaves character, encounter and audit unchanged | `tests/test_action_economy_store.py`, `tests/test_turn_commit_workflow.py` |
| T-4.3 | Exercise portable/current session JSON | Canonical action-economy fields round-trip through session and portable helpers; removed economy spell/resource aliases are not emitted or accepted | `tests/test_action_economy_package.py`, `tests/test_action_economy_legacy.py` |
| T-4.4 | Inspect persistence/API schema ownership | Session and encounter schemas use canonical domain models/fields; no compatibility projection function or service-local storage decoder is called | `tests/test_action_economy_compat_cutover.py`, `tests/test_patterns.py` |

### WP-5

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-5.1 | Scan the named production and test scopes | Removed module, aliases, compatibility validators/serializers/properties, kwargs forwarding and wrapper exports do not return | `tests/test_action_economy_cleanup.py`, `tests/test_action_economy_compat_cutover.py`, `tests/test_patterns.py` |
| T-5.2 | Run focused action-economy regression set | Canonical fixtures cover model, executor, store, attack, reset, session, API and workflow behavior with no compatibility fixture remaining | `tests/test_action_economy_package.py`, `tests/test_action_economy_actor_resolution.py`, `tests/test_action_economy_executor.py`, `tests/test_action_economy_store.py` |
| T-5.3 | Run the full repository gate | Python tests/lint/format and existing frontend tests/build pass with no unrelated allowance added | `scripts/gate.sh` and `tests/test_patterns.py` |
| T-5.4 | Verify acceptance record | ADR-0050 status and required human signoff are recorded before production merge; the final patch contains no runtime migration shim or new dependency | `docs/adr/0050-action-economy-compatibility-removal.md`, `tests/test_action_economy_compat_cutover.py` |

## 3. Work Packages

### WP-1: Inventory cleanup surfaces and regression guards
- **Code-writer:** Python Developer
- **Files:** `tests/test_action_economy_compat_cutover.py` (new),
  `tests/test_action_economy_cleanup.py`,
  `tests/test_action_economy_resources.py`,
  `tests/test_action_economy_resolutions.py`,
  `tests/test_action_economy_store.py`, `tests/test_patterns.py`.
- **Inputs:** Current compatibility surfaces in action-economy models,
  `Character`, encounters, services and named tests; ADR-0050 remains proposed.
- **Outputs:** A caller/effect/export inventory, focused AST/text guards,
  canonical mechanic/storage characterizations and a test-only implementation
  guard.
- **Acceptance criteria:** T-1.1 through T-1.3 pass. Existing live callers and
  fixtures are classified as migrated, rejected or retired. Target checks name
  their exact paths/symbols, do not ban general dictionaries/`Any`, and leave
  production files unchanged. Human acceptance remains a prerequisite for
  every later production package.
- **Patterns used/created:** PAT-SPEC-001, PAT-ARCH-008; none created.

### WP-2: Make action-economy and actor models canonical
- **Code-writer:** Python Developer
- **Files:** `app/models/action_economy/__init__.py`,
  `app/models/action_economy/actors.py`,
  `app/models/action_economy/resources.py`,
  `app/models/action_economy/state.py`,
  `app/models/action_economy/legacy.py` (remove),
  `app/models/character/character.py`, `app/models/encounter.py`,
  `tests/test_action_economy_models.py`,
  `tests/test_action_economy_package.py`,
  `tests/test_action_economy_resources.py`,
  `tests/test_action_economy_legacy.py`,
  `tests/test_action_economy_cleanup.py`, `tests/test_patterns.py`.
- **Inputs:** WP-1 passes; typed character submodels exist; actor ownership is
  fixed by ADR-0047/PAT-ARCH-021; ADR-0050 is human-accepted.
- **Outputs:** Canonical `Character`/`NPCProfile` mechanics, exact exports and
  `PersistentEconomyProfile` limited to typed combat/resource state; all listed
  model compatibility surfaces are removed.
- **Acceptance criteria:** T-2.1 through T-2.4 pass. Character/NPC resources
  use `PersistentResourceState` and `remaining/maximum`; spell slots/spells,
  proficiency and skill fields are typed/current. No runtime decoder, legacy
  subclass, serializer, private projection state, profile/resource property
  bridge, `Character` migration, participant/encounter alias, state shorthand or
  custom integer/dict/index equality survives.
- **Patterns used/created:** PAT-ARCH-021, PAT-ARCH-026, PAT-SPEC-001; none
  created.

### WP-3: Migrate mechanics and remove service compatibility APIs
- **Code-writer:** Python Developer
- **Files:** `app/services/action_economy_service.py`,
  `app/services/action_economy_resolutions.py`,
  `app/services/action_economy_executor.py`,
  `app/services/action_economy_effects.py`,
  `app/services/action_economy_transitions.py`,
  `app/services/encounter_transitions.py`, `app/services/turn_workflow_service.py`,
  `app/intelligence/tools/attack.py`, `app/type_defs.py`,
  `tests/test_action_economy_service.py`,
  `tests/test_action_economy_executor.py`,
  `tests/test_action_economy_actor_resolution.py`,
  `tests/test_action_economy_resolutions.py`,
  `tests/test_action_economy_reset.py`,
  `tests/test_action_economy_transitions.py`,
  `tests/test_action_economy_attack.py`,
  `tests/test_turn_workflow_service.py`,
  `tests/test_turn_commit_workflow.py`, `tests/test_action_economy_cleanup.py`.
- **Inputs:** WP-2 is complete; service orchestration, store-free copy-first
  execution, `PlanRng` and atomic commit contracts remain in force.
- **Outputs:** Canonical typed callers/fields and explicit signatures; service
  kwargs aliases, module-level preview wrapper and old state access are gone.
- **Acceptance criteria:** T-3.1 through T-3.4 pass. Participant ownership
  selects exactly one typed actor; the explicit service/protocol `preview`
  remains, but `app.services.action_economy_service.preview` is not exported.
  `character_profile`, `npc` and `session_store` cannot bind as aliases.
  Mechanics, errors, copy-first behavior, pending effects and atomic commits
  remain characterized; no fallback probes are added.
- **Patterns used/created:** PAT-ARCH-021, PAT-ARCH-026, PAT-SPEC-001; none
  created.

### WP-4: Cut over session, API and persistence boundaries
- **Code-writer:** Python Developer
- **Files:** `app/schemas/v1.py`, `app/api/v1/session.py`,
  `app/services/encounter_service.py`, `app/services/repo_helpers.py`,
  `app/services/repos.py`, `app/models/character/character.py`,
  `tests/test_session_character_api.py`, `tests/test_encounter_api.py`,
  `tests/test_action_economy_store.py`,
  `tests/test_action_economy_package.py`,
  `tests/test_action_economy_legacy.py`,
  `tests/test_action_economy_compat_cutover.py`, `tests/test_patterns.py`.
- **Inputs:** WP-2 rejects removed forms; WP-3 uses canonical fields;
  persistence remains SQLite JSON text behind `SessionStore`.
- **Outputs:** Canonical API schemas and create/read/save/commit validation;
  session/portable helpers round-trip current action-economy values; fixtures
  contain no old documents.
- **Acceptance criteria:** T-4.1 through T-4.4 pass. API/model/store writes
  reject old JSON without partial session/audit updates, reads perform no
  migration, and valid commits remain atomic. No SQL migration, converter,
  serializer, decoder or dependency is added.
- **Patterns used/created:** PAT-ARCH-005, PAT-ARCH-008, PAT-ARCH-026,
  PAT-SPEC-001; none created.

### WP-5: Migrate remaining fixtures and close the cleanup ratchet
- **Code-writer:** Python Developer
- **Files:** `tests/test_action_economy_cleanup.py`,
  `tests/test_action_economy_compat_cutover.py`,
  `tests/test_action_economy_package.py`,
  `tests/test_action_economy_executor.py`,
  `tests/test_action_economy_store.py`,
  `tests/test_action_economy_attack.py`,
  `tests/test_action_economy_reset.py`,
  `tests/test_action_economy_actor_resolution.py`,
  `tests/test_turn_workflow_service.py`,
  `tests/test_turn_commit_workflow.py`, `tests/test_patterns.py`,
  `docs/adr/0050-action-economy-compatibility-removal.md`.
- **Inputs:** WP-2 through WP-4 focused tests pass; ADR-0050 is accepted or
  this package remains blocked; no pattern-status change is requested.
- **Outputs:** Canonical remaining fixtures, final absence inventory, recorded
  signoff and full-gate evidence.
- **Acceptance criteria:** T-5.1 through T-5.4 pass. No old shape remains in
  fixtures or production paths; no shim, hardening, dependency or unrelated
  allowance exists. Required signoff is recorded and the full gate passes.
- **Patterns used/created:** PAT-SPEC-001, PAT-ARCH-021, PAT-ARCH-026; none
  created.

## 4. Other Details (at most ten lines)
- **Risks:** Existing local databases/clients using removed JSON must be reset or rewritten; strict rejection is intentional.
- **Rollback plan:** Revert the cutover commit as one unit before launch; do not add an in-place compatibility migration to old data.
- **Patterns applied:** PAT-ARCH-008, PAT-ARCH-021, PAT-ARCH-026, PAT-SPEC-001; PAT-ARCH-005 where API contracts apply.
- **Patterns created:** none.
- **Non-goals:** runtime data migration, old wire/storage support, schema normalization, production hardening, dependency additions, frontend redesign or unrelated model cleanup.
- **Acceptance:** explicit human acceptance of ADR-0050 precedes production edits; successful WP-1 through WP-5 tests and `scripts/gate.sh` are required for completion.
