---
id: SPEC-0066
requirement: REQ-0074
adr: ADR-0051
status: accepted
date: 2026-12-12
---

# Complete the SQLite repository-package cutover

## 1. Requirement

[REQ-0074](../requirements/LOG.md#req-0074);
[ADR-0051](../adr/0051-repository-package-cutover.md) (accepted).

- Use one `SqliteDatabase` shared by session, message, turn and world
  repositories, exposed through a thin `SqliteSessionStore` facade.
- Keep the current `SessionStore`/`WorldStore` call boundary; the factory
  returns the same facade object for `session` and `world`, with no compatibility
  alias or dual factory.
- The database alone owns connection setup, locking, migration, interrupted
  message recovery and close; JSON-backed reads and results remain copy-isolated.
- Turn commit continues to atomically own draft/state, committed turn, audit and
  final-intent/receipt message writes; production cuts over only after direct and
  regression coverage passes.
- Remove `app/services/repos.py` last. Path-only updates to
  PAT-ARCH-001/PAT-ARCH-002/PAT-ARCH-008 and their checks remain pending human
  sign-off and SHALL not be promoted by this spec.

## 2. Test Spec

Run each package's direct suite with `./venv-dnd-server/bin/python -m pytest`
before the shared regression suite. Tests are written before production edits;
all SQLite handles are closed, thread tests are bounded, and assertions use
observable repository/factory behavior except where an explicit structural
ownership check is named.

### WP-1

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-1.1 | Import `app.repos.db`, `sessions`, `messages`, `turns` and `world` and import every helper they use | Every module imports successfully, no import references `app.services.repo_helpers`, and all helper imports resolve from `app.repos.repo_helpers` | `tests/test_repo_helpers.py`, `tests/test_patterns.py` |
| T-1.2 | Feed nested JSON and repeated row projections through helper functions | `deepcopy_json` and `message`/`entity`/committed-turn projections produce fresh nested values; timestamps and `None`/boolean canon/evidence shapes are preserved | `tests/test_repo_helpers.py` |
| T-1.3 | Inspect helper ownership | `app/repos/repo_helpers.py` contains no SQLite, threading, connection, transaction, store construction or close ownership and remains class-free | `tests/test_patterns.py` |

### WP-2

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-2.1 | Open fresh, v1, half-applied and newer-version file databases through `SqliteDatabase` | Fresh and old databases reach the current ladder while retaining rows, half-applied steps are idempotent, migration failure rolls back/closes, and a newer version is left untouched with a warning | `tests/test_repos_db.py`, `tests/test_store_migration.py` |
| T-2.2 | Reopen a database containing queued/running messages and then reopen it again | Only interrupted rows become `error` with the existing reason/meta, timestamps advance once, terminal rows are unchanged, the second open is a no-op, and logs contain no message id/content | `tests/test_repos_db.py`, `tests/test_sqlite_store.py` |
| T-2.3 | Exercise concurrent reads/writes and close through the shared database and legacy facade | A single lock serializes one connection; the legacy `SqliteSessionStore` and domain repositories receive that exact `SqliteDatabase`; legacy close delegates to the database and is performed once; later connection use fails rather than reopening implicitly | `tests/test_repos_db.py` |
| T-2.4 | Inspect production Python for SQLite lifecycle ownership | `sqlite3.connect` and connection/lock/migration/recovery lifecycle construction exist only in `app/repos/db.py`; `app/services/repos.py` is a temporary delegating consumer with no duplicate lifecycle implementation or direct close ownership | `tests/test_patterns.py` |

### WP-3

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-3.1 | Use direct `SqliteSessionRepo` and `SqliteMessageRepo` instances sharing one database for session and message CRUD | Session existence, campaign setup, character/encounter, client-id lookup, ordering, status, revision and canon behavior matches the existing store contract and unknown ids retain `None`/`KeyError` behavior | `tests/test_repos_sessions_messages.py` |
| T-3.2 | Mutate session state and audit through the direct session repository, including injected failure | State and audit commit together; stale/invalid ownership fails without either write; returned and subsequently read nested values do not alias inputs or each other | `tests/test_repos_sessions_messages.py`, `tests/test_mutation_store.py` |
| T-3.3 | Run the existing session/message characterization suite as the behavior baseline for the new direct tests | Character, campaign, correction, kind, snapshot, helper, API and worker assertions remain unchanged and are matched by direct repository outcomes | `tests/test_session_character_store.py`, `tests/test_campaign_setup_store.py`, `tests/test_message_corrections_store.py`, `tests/test_message_kind.py`, `tests/test_message_snapshot.py`, `tests/test_messages_helper.py` |

### WP-4

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-4.1 | Use direct `SqliteTurnRepo` for draft lifecycle, commit, replay and display state | Draft validation/revision/lifecycle, idempotent replay, receipt/final-intent links and display behavior match the current store contract | `tests/test_repos_turns_world.py`, `tests/test_turn_store.py` |
| T-4.2 | Inject failure during each material phase of `commit_turn` | Draft, character/encounter state, committed turn, audit and both messages all roll back or all commit; no partial replay identity survives | `tests/test_repos_turns_world.py`, `tests/test_turn_store.py`, `tests/test_mutation_store.py` |
| T-4.3 | Read and return nested draft/turn/economy/audit/receipt and world evidence/alias structures, then mutate them | Inputs, stored rows, commit results, replays and repeated reads are mutually copy-isolated while scalar/temporal values are preserved | `tests/test_repos_turns_world.py`, `tests/test_turn_store.py`, `tests/test_world_store.py` |
| T-4.4 | Use direct `SqliteWorldRepo` for entity/note CRUD, scope, ordering and persistence | Unknown-id, editable-field, global/session campaign scope, evidence round-trip, note ownership and delete semantics remain unchanged | `tests/test_repos_turns_world.py`, `tests/test_world_store.py`, `tests/test_campaign_notes_store.py` |

### WP-5

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-5.1 | Construct default repositories for memory, relative and absolute SQLite URLs and seed sample data | All URL validation and seeding behavior remains; one composed facade is returned as the identical `session` and `world` object, backed by one shared database | `tests/test_repos_factory.py` |
| T-5.2 | Build production services from the `app.repos` factory, invoke representative routes and shut down the app | `app.main`/`build_services` use the composed facade, runtime services share it, REST/worker behavior remains observable, and app shutdown closes that one database owner | `tests/test_main_wiring.py`, `tests/test_build_services.py`, `tests/test_single_session_model.py`, `tests/test_world_api.py` |
| T-5.3 | Inspect imports and repository files after cutover | No production or test import names `app.services.repos`, no compatibility export or `app/services/repos.py` exists, and only `app/repos/db.py` is the SQLite owner | `tests/test_patterns.py`, `tests/test_cleanup_surfaces.py` |
| T-5.4 | Run all existing Python regressions through the new factory/facade path | The full Python test set and `scripts/gate.sh` pass without requiring the monolith | all files in the WP-5 **Files** list |

## 3. Work Packages

### WP-1: Repair helper ownership and repository imports
- **Code-writer:** Python Developer
- **Files:** `app/repos/repo_helpers.py`, `app/repos/db.py`,
  `app/repos/sessions.py`, `app/repos/messages.py`, `app/repos/turns.py`,
  `app/repos/world.py`, `tests/test_repo_helpers.py`, `tests/test_patterns.py`.
- **Inputs:** The helper module already exists at
  `app/repos/repo_helpers.py`; domain modules are present but currently import
  the deleted `app.services.repo_helpers`. Helper behavior is pure and must
  support row projection, JSON copying, draft/commit preparation, mutation
  validation, query preparation and `sqlite_path`.
- **Outputs:** Add failing import/copy/ownership tests first, then make every
  `app/repos` module import its helper functions from
  `app.repos.repo_helpers`; retain or relocate only helper code that is pure and
  has no database lifecycle/transaction ownership. Update the helper-specific
  structural check to its actual path without changing PAT-ARCH-001/002/008
  semantics or status.
- **Acceptance criteria:** T-1.1 through T-1.3 pass. Importing any domain
  repository and running its direct helper tests requires no monolith or deleted
  helper module. Fresh nested projections and JSON values are isolated, and
  validation/error behavior is unchanged.
- **Patterns used/created:** PAT-ARCH-001 applied; PAT-SPEC-001 applied as a
  proposed test-first cleanup rule; none created.

### WP-2: Consolidate and delegate SQLite database lifecycle
- **Code-writer:** Python Developer
- **Files:** `app/repos/db.py`, `app/services/repos.py`,
  `tests/test_repos_db.py`,
  `tests/test_store_migration.py`, `tests/test_sqlite_store.py`,
  `tests/test_patterns.py`.
- **Inputs:** WP-1 leaves `app.repos.db.SqliteDatabase` importing pure helpers
  from `app.repos.repo_helpers`. The current migration ladder reaches v13,
  uses ordered explicit transactions and must retain PAT-ARCH-008's append-only
  behavior. Human sign-off is required before changing the mechanically
  enforced physical-owner assertions for PAT-ARCH-002/PAT-ARCH-008.
- **Outputs:** Write direct database tests first, then make `SqliteDatabase`
  the sole owner of one `check_same_thread=False` connection, one lock, base
  schema, foreign keys, the contiguous migration ladder, interrupted-message
  recovery and close. In `app/services/repos.py`, retain the legacy public
  facade and methods only as temporary consumers of one `SqliteDatabase`;
  remove their duplicate connection, lock, schema, migration and recovery
  construction, borrow the database's handle and lock for existing methods, and
  make close delegate to that database. Provide only the explicit locked
  read/transaction contexts and session-existence helper needed by domain
  repositories. Adapt migration/recovery and legacy-delegation regressions to
  the database owner and update executable path checks only under the required
  human sign-off; do not wire the new production facade, delete
  `app/services/repos.py`, or modify accepted pattern documents or INDEX status.
- **Acceptance criteria:** T-2.1 through T-2.4 pass and
  `tests/test_repos_db.py tests/test_store_migration.py
  tests/test_sqlite_store.py tests/test_patterns.py` pass. Fresh and historical
  databases preserve data and the current schema; recovery is idempotent and
  count-only; migrations are atomic; concurrent operations use one lock; close
  has one owner and the temporary legacy facade delegates to it once. No domain
  repository or legacy lifecycle method opens, migrates, recovers or directly
  closes a connection of its own; the legacy module remains available and is not
  production-cutover work.
- **Patterns used/created:** PAT-ARCH-002, PAT-ARCH-008 and PAT-SPEC-001 applied
  pending the stated path-approval; none created.

### WP-3: Directly test and cut over session/message repositories
- **Code-writer:** Python Developer
- **Files:** `app/repos/sessions.py`, `app/repos/messages.py`,
  `tests/test_repos_sessions_messages.py`,
  `tests/test_session_character_store.py`,
  `tests/test_campaign_setup_store.py`,
  `tests/test_message_corrections_store.py`, `tests/test_message_kind.py`,
  `tests/test_message_snapshot.py`, `tests/test_messages_helper.py`,
  `tests/test_mutation_store.py`.
- **Inputs:** `SqliteDatabase` is the complete shared lifecycle owner and the
  pure helpers are importable from `app.repos.repo_helpers`. Direct repository
  instances receive that database explicitly; no facade or production factory
  is needed to execute this package.
- **Outputs:** Add direct session/message tests first. Complete
  `SqliteSessionRepo` and `SqliteMessageRepo` behavior for session creation and
  snapshots, campaign setup, character/encounter state, audited mutation,
  message CRUD/status/revision/canon and client-id lookup. Every multi-write
  session mutation uses one database transaction, every public JSON-bearing
  result is fresh, and no repository owns a connection, lock, migration,
  recovery or close path.
- **Acceptance criteria:** T-3.1 through T-3.3 pass for the direct package and
  named regressions. Session existence, error types, timestamp semantics,
  message order/status/meta behavior, edit revision history, campaign linkage,
  state/audit atomicity and copy isolation match the pre-cutover contract.
- **Patterns used/created:** PAT-ARCH-001 and PAT-ARCH-002 applied; none
  created.

### WP-4: Directly test turn and world atomicity and copy isolation
- **Code-writer:** Python Developer
- **Files:** `app/repos/turns.py`, `app/repos/world.py`,
  `app/repos/repo_helpers.py`, `tests/test_repos_turns_world.py`,
  `tests/test_turn_store.py`, `tests/test_world_store.py`,
  `tests/test_campaign_notes_store.py`, `tests/test_mutation_store.py`.
- **Inputs:** `SqliteDatabase`, helper imports and direct session/message
  repositories are available. Direct `SqliteTurnRepo` and `SqliteWorldRepo`
  instances receive one explicit database handle; no production facade or
  import switch is required.
- **Outputs:** Add direct turn/world tests first. Complete turn draft, commit,
  replay, receipt and display behavior plus world entity/note behavior.
  `commit_turn` must use one transaction for draft terminalization, supplied
  character/encounter state, committed row, mutation audit and both message
  inserts; world operations must use the shared transaction boundary. Keep
  deep copies at JSON boundaries and preserve idempotent replay without
  introducing caller-side coordination.
- **Acceptance criteria:** T-4.1 through T-4.4 pass for the direct package and
  named regressions. Injected commit failures leave no partial turn, state,
  audit or messages; repeated reads/replay/results do not alias; world/note
  ownership, scope, filters, evidence and ordering remain unchanged. No turn or
  world repository opens, migrates or closes SQLite itself.
- **Patterns used/created:** PAT-ARCH-001, PAT-ARCH-002 and PAT-ARCH-008 applied;
  none created.

### WP-5: Wire the production facade and delete the monolith last
- **Code-writer:** Python Developer
- **Files:** `app/repos/__init__.py`, `app/main.py`, `app/factory.py`,
  `app/services/repos.py` (delete after tests pass), `tests/conftest.py`,
  `tests/test_action_economy_actor_resolution.py`,
  `tests/test_action_economy_attack.py`, `tests/test_action_economy_store.py`,
  `tests/test_build_services.py`, `tests/test_campaign_notes_store.py`,
  `tests/test_campaign_prompt_api.py`, `tests/test_campaign_setup_api.py`,
  `tests/test_campaign_setup_narrator.py`,
  `tests/test_campaign_setup_store.py`,
  `tests/test_character_dice_dispatch.py`, `tests/test_character_wiring.py`,
  `tests/test_combat_mutation.py`, `tests/test_creatures_wiring.py`,
  `tests/test_detect_replay.py`, `tests/test_game_mutation_api.py`,
  `tests/test_game_mutation_service.py`, `tests/test_inference_reply.py`,
  `tests/test_inference_streaming.py`, `tests/test_local_auth_boundaries.py`,
  `tests/test_main_wiring.py`, `tests/test_message_corrections_store.py`,
  `tests/test_message_kind.py`, `tests/test_message_snapshot.py`,
  `tests/test_messages_helper.py`, `tests/test_mutation_store.py`,
  `tests/test_mutation_workflow.py`, `tests/test_patterns.py`,
  `tests/test_reference_route.py`, `tests/test_reference_weapons_route.py`,
  `tests/test_reference_wiring.py`, `tests/test_repos_db.py`,
  `tests/test_repos_factory.py`,
  `tests/test_rest_streaming.py`, `tests/test_rules_wiring.py`,
  `tests/test_session_character_store.py`,
  `tests/test_single_session_model.py`, `tests/test_slash_dispatch.py`,
  `tests/test_sqlite_store.py`, `tests/test_store_migration.py`,
  `tests/test_tool_calling.py`, `tests/test_tool_descriptions.py`,
  `tests/test_turn_draft_service.py`, `tests/test_turn_interview.py`,
  `tests/test_turn_store.py`, `tests/test_world_api.py`,
  `tests/test_world_detection_api.py`,
  `tests/test_world_detection_worker.py`, `tests/test_world_injection.py`,
  `tests/test_world_store.py`, `tests/test_cleanup_surfaces.py`.
- **Inputs:** WP-1 through WP-4 direct suites pass. The broad
  `SessionStore` and `WorldStore` Protocol method inventories are stable.
  ADR-0051's selected shape and any required path-only pattern-linter change
  have human sign-off; neither pattern status nor unrelated user edits may be
  overwritten.
- **Outputs:** Add facade/factory regressions first. Create
  `app/repos/__init__.py` with a thin `SqliteSessionStore` that composes all
  four domain repositories on one `SqliteDatabase`, delegates the complete
  Protocol surface and owns facade-level close delegation only. Export
  `make_default_repos` and `seed_sample_data` from `app.repos`, update
  production and test imports, and make `make_default_repos` return one shared
  object under both keys. Run direct and regression suites, then delete
  `app/services/repos.py`; add a structural check that prevents reintroduction.
  No wrapper alias for the old module and no accepted pattern/INDEX status
  promotion is produced. Move any test access to the old store's private
  `_conn` into direct database tests or an explicit failure-injection seam.
  Add normal app shutdown of the facade's single database, while continuing
  to fail soft at the existing shutdown boundary.
- **Acceptance criteria:** T-5.1 through T-5.4 pass, including
  `scripts/gate.sh`. Production creates and closes the same shared facade
  through `app.repos` and the app shutdown hook closes it once; session and
  world behavior remains unchanged; the old
  module and every old import are absent. Direct packages and all named
  regressions pass before deletion. Existing user changes are preserved, and
  no files are staged or committed.
- **Patterns used/created:** PAT-ARCH-001, PAT-ARCH-002, PAT-ARCH-008 and
  PAT-SPEC-001 applied; none created.

## 4. Other Details (at most ten lines)
- **Risks:** A facade method omission, a second SQLite owner, or an early import switch can silently change routing, migration, rollback or shutdown behavior; structural inventories and direct tests gate deletion.
- **Rollback plan:** Revert only the active package as one unstaged diff; before WP-5 deletion restore the old production import, and after deletion restore the whole facade cutover rather than adding a shim.
- **Patterns applied/created:** PAT-ARCH-001, PAT-ARCH-002 and PAT-ARCH-008 applied as existing references; proposed PAT-SPEC-001 governs test-first cleanup; none created and none promoted.
- **Human acceptance:** ADR-0051 and the PAT-ARCH-002/PAT-ARCH-008 physical-owner path amendments remain proposed until explicit sign-off; accepted pattern files and INDEX status remain untouched by drafting.
- **Non-goals:** DI redesign, Protocol narrowing, new schema steps, frontend changes, persistence scale work, compatibility aliases, migration of unrelated services, backlog/ADR mutation, staging and commits.
