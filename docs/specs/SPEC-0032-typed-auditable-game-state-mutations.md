---
id: SPEC-0032
requirement: REQ-0043
adr: ADR-0027
status: draft
date: 2026-12-05
---

# Safe, typed, auditable game-state mutations

## 1. Requirement

[REQ-0043](../requirements/LOG.md#req-0043); [ADR-0027](../adr/0027-typed-auditable-game-state-mutations.md) (accepted).

- All character and gameboard commands enter through one local-token-protected
  `POST /api/v1/sessions/{session_id}/mutations` endpoint. Its body is one closed
  extra-field-rejecting Pydantic discriminated union; generic patch or document
  replacement is forbidden.
- One explicit typed-mutator registry maps only declared union members to typed
  handlers. Client input selects a discriminator, never a callable/store method,
  caller source, session, target outside the declared command, or audit metadata.
- Mutators MUST operate on copied, validated domain models and preserve the model's invariants; callers MUST NOT edit store-returned dictionaries.
- Session/target linkage and command validity MUST be checked by one service boundary, while the store atomically commits state and audit evidence.
- REST MUST retain the local-token dependency; virtual-DM callers, if later
  approved, MUST use the same service and worker/tool boundary. Human sign-off
  accepts the ADR-0027 hybrid and PAT-ARCH-018, but every package remains
  approval-gated and no product code is authorized.

## 2. Test Spec

Tests are offline unless a package explicitly names route/OpenAPI coverage. Store
tests use `:memory:` or temporary files. Human acceptance of the architecture
does not execute or approve implementation: every package remains gated by its
own explicit approval. After approved implementation, run focused tests plus
`tests/test_patterns.py` and the slice command.

### WP-1: Character command models and copy-safe mutators

| ID | Exercise | Expected outcome | Target |
|---|---|---|---|
| T-1.1 | Reject broad/unknown command input | Every union member has a closed named discriminated shape, forbids extra fields and nulls, and has bounded positive amounts/valid identifiers; unknown variants are rejected | `tests/test_game_mutation_models.py` |
| T-1.2 | Damage/heal/temp-HP invariants | Temporary HP absorbs damage first, ordinary HP is clamped to `0..hp_max`, healing cannot exceed max, and negative amounts fail without changing the source model | `tests/test_character_mutators.py` |
| T-1.3 | Condition invariants | Add/remove is normalized and deduplicated, respects the eight-condition limit, and returns a validated copy rather than mutating the input | `tests/test_character_mutators.py` |
| T-1.4 | Level-up invariants | One approved class advances once, total level never exceeds 20, compact `Character.level` and `CharacterProgression.total_level` reconcile, and failed progression leaves the character unchanged | `tests/test_character_mutators.py` |

### WP-2: Atomic audit storage

| ID | Exercise | Expected outcome | Target |
|---|---|---|---|
| T-2.1 | Additive migration | Fresh and old-file stores gain only the mutation-audit table at the next contiguous migration version and reopen idempotently without row loss | `tests/test_store_migration.py`, `tests/test_mutation_store.py` |
| T-2.2 | State/audit commit | A validated coupled character/gameboard result and one audit row commit in one transaction; returned values are fresh copies | `tests/test_mutation_store.py` |
| T-2.3 | Rollback | Serialization, invariant, foreign-session, or injected SQLite failure produces no state change and no audit row | `tests/test_mutation_store.py` |
| T-2.4 | Audit bounds/privacy | Timestamp, source, command, session/target ids, outcome, and bounded reason are stored; prompts, bearer tokens, and arbitrary payloads are absent | `tests/test_mutation_store.py` |

### WP-3: Character mutation service and REST surface

| ID | Exercise | Expected outcome | Target |
|---|---|---|---|
| T-3.1 | Authorization/target checks | Local-token, existing-session, existing-character, and character-target checks map to stable 401/404/409 outcomes before persistence | `tests/test_game_mutation_service.py`, `tests/test_game_mutation_api.py` |
| T-3.2 | Registry dispatch | Every closed-union member has exactly one explicit typed-registry entry; damage, heal, temp-HP, condition, and level-up variants invoke only that handler once and return committed state plus audit id | `tests/test_game_mutation_service.py`, `tests/test_game_mutation_api.py` |
| T-3.3 | API and failure contract | Exactly one `POST /api/v1/sessions/{session_id}/mutations` operation accepts the closed union; unknown tags, extras, and malformed/null values return 422; per-command POST/PATCH/PUT replacement routes are absent; failures leave state/audit unchanged | `tests/test_game_mutation_api.py`, `tests/test_openapi.py` |

### WP-4: Combat outcome and linked gameboard transition

| ID | Exercise | Expected outcome | Target |
|---|---|---|---|
| T-4.1 | Linked combat outcome | Through the sole session mutation endpoint, a named damage/heal/condition outcome updates the linked participant and copied character together, while an unlinked monster only changes encounter state | `tests/test_combat_mutation.py`, `tests/test_game_mutation_api.py` |
| T-4.2 | Encounter transition invariants | Missing encounter/participant, inactive encounter, wrong character link, invalid HP/conditions, and stale target all fail with no writes or audit | `tests/test_combat_mutation.py` |
| T-4.3 | Atomicity and migration | Existing structural encounter behavior and turn/participant ordering remain stable; command outcome routes no longer use commandless HP/condition PATCH or ad-hoc JSON sync in `save_encounter`; failure rolls back encounter, character, and audit together | `tests/test_encounter_service.py`, `tests/test_encounter_store.py`, `tests/test_combat_mutation.py` |

### WP-5: Virtual-DM workflow boundary and compensation

| ID | Exercise | Expected outcome | Target |
|---|---|---|---|
| T-5.1 | Server-owned dispatch | An approved tool may select only a registered typed service command; client context cannot choose a repository method or override session/target/source | `tests/test_mutation_workflow.py` |
| T-5.2 | Workflow failure mapping | Validation/invariant failure, unknown session/target, and storage failure become deterministic tool-safe errors with no claimed successful outcome | `tests/test_mutation_workflow.py` |
| T-5.3 | Multi-step compensation | If an approved workflow contains a post-commit step that fails, a named compensation command runs once, is audited, and restores the declared domain pre-state; retry remains idempotent | `tests/test_mutation_workflow.py` |
| T-5.4 | Single-step workflows | Character/combat commands achievable in one transaction do not invent unnecessary compensation and call the same service as REST | `tests/test_mutation_workflow.py`, `tests/test_game_mutation_service.py` |

## 3. Work Packages

### WP-1: Character command models and copy-safe mutators

- **Files:** `app/schemas/mutations.py` (new), `app/models/character/character.py`,
  `app/models/character/progression.py`, `app/services/character_mutations.py` (new),
  `tests/test_game_mutation_models.py` (new), `tests/test_character_mutators.py` (new).
- **Inputs:** Existing `Character`, `CharacterProgression`, `MutableDomainModel`,
  domain invariant conventions, and REQ-0043 command names (damage, heal,
  temp HP, condition add/remove, level-up). This package defines the command
  contract used by later packages; it performs no HTTP or persistence I/O.
- **Outputs:** A finite Pydantic discriminated union of closed request/command
  members (`extra="forbid"`), bounded pure typed mutators, a serialized resulting
  character, and a documented reconciliation rule between compact character
  level/class fields and progression. Adding a union member also requires one
  explicit registry entry. Every mutator loads/copies input and returns a newly
  validated model.
- **Acceptance criteria:** T-1.1 through T-1.4 pass. No command accepts arbitrary
  dictionaries or field names. Invalid mutation never changes the source object.
  Damage consumes temporary HP before ordinary HP; condition operations use the
  existing normalizer; level-up advances exactly one named existing/new class and
  leaves both representations equal. Maximum level and malformed progression are
  domain errors. No route, store, tool, or frontend file is changed.
- **Patterns used/created:** accepted
  [PAT-ARCH-018](../patterns/architecture/PAT-ARCH-018-typed-auditable-state-mutations.md);
  accepted PAT-ARCH-005 for typed boundaries. No pattern is created.

### WP-2: Atomic audit storage

- **Files:** `app/services/repos.py`, `app/type_defs.py`,
  `tests/test_mutation_store.py` (new), `tests/test_store_migration.py`.
- **Inputs:** The WP-1 command/result model and the current `SqliteSessionStore`
  migration ladder; this implementation MUST select the then-next contiguous
  version and MUST NOT reuse a migration version allocated by another approved spec.
  Character and encounter documents are JSON-safe validated dictionaries.
- **Outputs:** One additive audit table and narrow `SessionStore` methods that
  validate a session/target, persist only explicitly supplied character and/or
  encounter result plus one bounded audit row in a single SQLite transaction, list
  audit rows by session, and return fresh dictionaries. Audit fields are id,
  timestamp, source, command, session id, target type/id, outcome, and bounded
  reason/error. No prompt or credential field exists.
- **Acceptance criteria:** T-2.1 through T-2.4 pass. The write pre-serializes and
  revalidates both state and audit values before SQL; any validation,
  foreign-session/target, serialization, or SQLite exception rolls back all
  writes. Reads are session-scoped and bounded/default ordered by timestamp.
  There is no generic JSON replace method and no caller-supplied SQL or field map.
- **Patterns used/created:** accepted PAT-ARCH-018 and accepted PAT-ARCH-002/
  PAT-ARCH-008. No pattern is created.

### WP-3: Character mutation service and REST surface

- **Files:** `app/services/game_mutation_service.py` (new),
  `app/services/build_services.py`, `app/deps.py`,
  `app/api/v1/mutations.py` (new), `app/api/v1/__init__.py`,
  `app/schemas/mutations.py`, `tests/test_game_mutation_service.py` (new),
  `tests/test_game_mutation_api.py` (new), `tests/test_openapi.py`.
- **Inputs:** WP-1 exposes `CharacterMutationCommand` and copy-safe mutators; WP-2
  exposes the validated atomic state/audit transaction and session-scoped audit
  reader. Existing `require_local_token`, service-container, and FastAPI response
  conventions apply without client-controlled caller identity.
- **Outputs:** A service that loads fresh character state, checks session and target
  identity, dispatches exactly one member through an explicit typed-mutator registry,
  and performs exactly one commit; the sole authenticated mutation operation is
  `POST /api/v1/sessions/{session_id}/mutations` with the closed union; a typed
  result containing character and audit id; authenticated read-only audit listing;
  explicit HTTPException-compatible 401/404/409/422/500 mapping; OpenAPI updates.
- **Acceptance criteria:** T-3.1 through T-3.3 pass. Every accepted request is one
  declared union member, and every member has exactly one registered typed handler;
  no unregistered discriminator reaches dispatch. A client MAY send named command
  parameters but cannot select source, session from a body, target outside the
  declared command, audit text, repository method, callable, or replacement
  document. The route adapter contains no state rules and no raw store writes.
  Successful responses reflect committed state; failed operations are not reported
  as successful and expose no prompt/token/internal SQL.
- **Patterns used/created:** accepted PAT-ARCH-018; accepted PAT-ARCH-001 and
  PAT-ARCH-005. No pattern is created.

### WP-4: Combat outcome and linked gameboard transition

- **Files:** `app/models/encounter.py`, `app/services/encounter_transitions.py`,
  `app/services/encounter_service.py`, `app/services/game_mutation_service.py`,
  `app/services/repos.py`, `app/api/v1/encounter.py`, `app/schemas/mutations.py`,
  `tests/test_combat_mutation.py` (new), `tests/test_encounter_service.py`,
  `tests/test_encounter_store.py`, `tests/test_encounter_api.py`,
  `tests/test_game_mutation_api.py`.
- **Inputs:** WP-1 copy-safe character mutators and closed union commands, WP-2 atomic
  character/encounter/audit commit, and the existing active-encounter, participant,
  ordering, and linked-character semantics. This package owns the replacement of
  `save_encounter(..., sync_character=True)` behavior, not a generic encounter patch.
- **Outputs:** Typed combat-outcome union members registered for one participant;
  pure copied encounter transition; explicit linked/unlinked target behavior;
  integration through the sole mutation endpoint; one transaction for encounter,
  linked character, and audit; removal of repository-side ad-hoc linked JSON
  synchronization and removal/delegation of commandless participant HP/condition
  PATCH behavior.
- **Acceptance criteria:** T-4.1 through T-4.3 pass. A linked participant update is
  applied through the character mutator and copied into encounter state, whereas an
  unlinked target never changes a session character. Missing/stale/inactive/wrong-
  linkage/invariant failures produce no state or audit changes. Non-mutation
  encounter start/add/remove/advance/end behavior, status codes, ordering, and
  existing tests remain compatible. No arbitrary monster/gameboard replacement or
  direct router-to-store call is added.
- **Patterns used/created:** accepted PAT-ARCH-018; accepted PAT-ARCH-001/002/005.
  No pattern is created.

### WP-5: Virtual-DM workflow boundary and compensation

- **Files:** `app/services/game_mutation_workflow.py` (new),
  `app/services/game_mutation_service.py`, `app/services/build_services.py`,
  `app/services/tool_service.py`, one approved `app/intelligence/tools/*.py`
  selected by the approval record, `tests/test_mutation_workflow.py` (new),
  `tests/test_game_mutation_service.py`.
- **Inputs:** Explicit human approval names the virtual-DM workflow, caller source,
  tool module, commands, preconditions, postconditions, and compensation action.
  The WP-3 service is available; the worker/tool boundary owns tool replies and
  receives server-owned context. No implementation begins when this metadata is absent.
- **Outputs:** A registered, typed adapter from that approved workflow to the
  mutation service, deterministic domain/storage error mapping, one audited
  single-transaction execution when possible, and a named idempotent compensation
  action only where an approved external post-step can fail after commit.
- **Acceptance criteria:** T-5.1 through T-5.4 pass. Client/tool text cannot select
  session, target, source, store method, arbitrary fields, or audit metadata. Failed
  preconditions never write; failed compensation reports an explicit unresolved
  state and does not silently retry. A retried compensated workflow has one effective
  business outcome and preserves both original and compensation audit evidence.
  A workflow that is representable as one transaction has no fictional rollback step.
- **Patterns used/created:** accepted PAT-ARCH-018 and accepted PAT-ARCH-004;
  accepted PAT-CODE-001 applies to workflow logging. No pattern is created.

## 4. Other Details (at most ten lines)

- **Risks:** compact session character/progression divergence; migration-version collisions; compensation can be underspecified.
- **Rollback:** disable new routes/tools and revert services before an additive migration; retain audit tables/data after deployment rollback.
- **Patterns applied:** accepted PAT-ARCH-018 plus accepted PAT-ARCH-001/002/004/005/008 and PAT-CODE-001.
- **Patterns created:** none.
- **Approval gate:** ADR-0027 and PAT-ARCH-018 are accepted; SPEC-0032 and WP-1
  through WP-5 remain draft/blocked pending explicit package approval, and no
  implementation is authorized.
- **Non-goals:** production identity/multi-user authorization, arbitrary patch APIs, attack/damage calculation, an attack engine, prompt/audit payload capture, or production audit retention policy.
- **Privacy:** audit reason/error is concise and MUST exclude bearer tokens, prompts, and full request documents.
