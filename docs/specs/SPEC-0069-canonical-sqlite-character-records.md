---
id: SPEC-0069
requirement: REQ-0077
adr: ADR-0053
status: draft
date: 2026-12-12
---

# Canonical SQLite character records

## 1. Requirement

[REQ-0077](../requirements/LOG.md#req-0077) under proposed
[ADR-0053](../adr/0053-canonical-sqlite-character-records.md).

- A validated backend `Character` row is the canonical persisted character;
  `sessions.character` is legacy data only after migration.
- A `session_characters` link binds a session to a canonical character id; a
  character remains independently readable and listable without a session.
- Session creation and character mutations persist the row and link atomically.
  Existing consumers continue to obtain the session character through
  `SessionStore`.
- Portable character documents remain explicit import/export projections and
  are not the SQLite storage format.
- The work is backend-only; no frontend source or UI is changed.

## 2. Test Spec

Run the named pytest targets during each package. New database tests use real
temporary-file or in-memory SQLite and no network. API tests use the existing
FastAPI `client` fixture and local-token helper. Each package is test-first:
add or amend its tests, observe the expected failure, then implement.

### WP-1

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-1.1 | Fresh database schema and migration idempotency | A fresh store has `characters(id, data, created_at, updated_at)` and `session_characters(session_id, character_id)`; foreign keys are enforced; `user_version` advances once and a reopen performs no data migration | `tests/test_store_migration.py` |
| T-1.2 | Version-13 database with legacy session character JSON | Opening the file creates one validated canonical row, one link, preserves the session and message data, and leaves the legacy column present but non-authoritative | `tests/test_store_migration.py` |
| T-1.3 | Backfill safety across duplicate ids and invalid legacy JSON | Equal-data reuse links to one row; unequal same-id data or malformed JSON fails the migration transaction without partially advancing `user_version` | `tests/test_store_migration.py` |
| T-1.4 | First-class repository reads | `get_character_by_id` returns a fresh validated dict, `list_characters` returns every row in deterministic id order, and an unknown id raises `KeyError` | `tests/test_session_character_store.py` |

### WP-2

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-2.1 | Session creation with and without a character | A character row and link are created with the session in one transaction; a bare session has no link and reads `None` | `tests/test_session_character_store.py`, `tests/test_session_character_api.py` |
| T-2.2 | Runtime read authority | After canonical row creation, changing legacy `sessions.character` directly does not change `get_character(session_id)` | `tests/test_session_character_store.py` |
| T-2.3 | Session mutation and turn commit | Canonical character updates modify the linked row, leave `sessions.character` unchanged, preserve target-id validation, and commit atomically with audit/turn state | `tests/test_mutation_store.py`, `tests/test_turn_store.py` |
| T-2.4 | Failed creation or mutation | Validation, duplicate-session, missing-link, wrong-character-id, or SQL failure leaves no orphan character/link and no partial session state | `tests/test_session_character_store.py`, `tests/test_mutation_store.py`, `tests/test_turn_store.py` |

### WP-3

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-3.1 | `GET /api/v1/characters/{character_id}` | A stored canonical `Character` returns 200 with the typed representation; an unknown id returns 404 `{"detail": "Character not found"}` | `tests/test_character_read_api.py` |
| T-3.2 | `GET /api/v1/characters` | The response is 200 with `{"characters": [...]}`, includes characters from all sessions, is deterministic, and returns an empty envelope on an empty store | `tests/test_character_read_api.py` |
| T-3.3 | Route contract and wiring | Both routes require the local token, use FastAPI response models, appear in the checked-in OpenAPI, and are registered in the production app | `tests/test_character_read_api.py`, `tests/test_openapi.py` |

### WP-4

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-4.1 | Existing character consumers through persisted links | Prompt, tool, encounter, mutation and action-economy paths still read their session character through the Protocol and observe canonical-row changes | `tests/test_character_persistence_integration.py` |
| T-4.2 | Portable-document boundary | A portable `vox-character` document round-trips through the existing conversion methods, while SQLite stores only canonical `Character.model_dump(mode="json")` data and no portable envelope | `tests/test_character_persistence_integration.py` |
| T-4.3 | Structural persistence cutover | Backend runtime SQL does not select, insert or update `sessions.character`; only the explicitly named migration/backfill may reference it | `tests/test_character_persistence_integration.py` |
| T-4.4 | Full backend verification | The focused character, migration, mutation, turn, prompt and OpenAPI suites pass together; the repository Python gate reports no regression | Test command in WP-4 acceptance criteria; `docs/api/openapi.json` drift test |

## 3. Work Packages

### WP-1: Add canonical character schema and migration
- **Code-writer:** Python Developer
- **Files:** `app/repos/db.py`, `app/repos/characters.py`,
  `app/repos/__init__.py`, `app/type_defs.py`,
  `tests/test_store_migration.py`, `tests/test_session_character_store.py`.
- **Inputs:** The current schema ends at `user_version=13`. Legacy canonical
  character JSON is nullable `sessions.character`; `Character.model_validate`
  in `app/models/character/character.py` owns strict runtime validation.
- **Outputs:** One append-only migration for `characters`, one for
  `session_characters`, and an idempotent version-gated backfill invoked only
  while moving old databases to the new schema version. A dedicated SQLite
  repository and facade/Protocol methods for `get_character_by_id` and
  `list_characters`; rows are fresh decoded dicts.
- **Acceptance criteria:** Add `characters(id TEXT PRIMARY KEY, data TEXT NOT
  NULL, created_at TEXT NOT NULL, updated_at TEXT NOT NULL)` and
  `session_characters(session_id TEXT PRIMARY KEY REFERENCES sessions(id),
  character_id TEXT NOT NULL REFERENCES characters(id))`. Foreign-key
  enforcement remains enabled. Backfill every non-null valid
  `sessions.character` before the new version is committed, create the link by
  session, preserve legacy source data and existing tables, and validate all
  copied payloads with `Character` before insertion. Equal duplicate payloads
  with the same id use one row; any unequal duplicate id or invalid payload
  rolls back the whole migration and prevents the version bump. Runtime listing
  order is deterministic by character id. Reads copy/decode data rather than
  returning a mutable shared object. Keep `sessions.character` physically
  present; no destructive column/table rebuild is allowed. T-1.1 through T-1.4
  pass. `get_character_by_id`/`list_characters` are present on `SessionStore`
  and the composed SQLite store, and unknown ids raise `KeyError`.
- **Patterns used/created:** PAT-ARCH-002 and PAT-ARCH-008 applied; PAT-ARCH-026
  guides canonical model ownership. No pattern created.

### WP-2: Cut session and mutation persistence over to character rows
- **Code-writer:** Python Developer
- **Files:** `app/repos/repo_helpers.py`, `app/repos/sessions.py`,
  `app/repos/turns.py`, `app/repos/characters.py`, `app/repos/__init__.py`,
  `tests/test_session_character_store.py`,
  `tests/test_session_character_api.py`, `tests/test_mutation_store.py`,
  `tests/test_turn_store.py`.
- **Inputs:** WP-1 has installed the `characters` and `session_characters`
  tables, backfilled legacy data, and exposed canonical-row repository methods.
  The existing `SessionStore.get_character(session_id)` remains the public
  session-scoped read used by services and workflows.
- **Outputs:** Session creation, normal mutation commits and committed-turn
  character updates persist and read `characters.data` plus the link; no
  runtime repository path reads or writes `sessions.character`.
- **Acceptance criteria:** Session creation with a character validates it once,
  inserts/updates the canonical row and session link, and inserts the session
  atomically; a session without a character creates no row/link. Reusing the
  same character id targets one row, and the supplied full valid character is
  the replacement state for updates. `get_character(session_id)` resolves
  `session_characters` then returns fresh validated canonical data; missing
  session raises `KeyError`, while a valid session with no link returns `None`.
  Session mutation and turn commit continue to require an existing linked
  character, reject a different target id, update the canonical row in the
  same transaction as state/audit/turn writes, and update row `updated_at`.
  On SQL or validation failure no partial session, character, link, audit or
  turn commit survives. SQL outside the WP-1 migration/backfill must not
  reference `sessions.character` for character persistence. Existing prompt,
  tool, encounter, mutation and action-economy callers require no API change.
  T-2.1 through T-2.4 pass.
- **Patterns used/created:** PAT-ARCH-001, PAT-ARCH-002 and PAT-ARCH-026
  applied; none created.

### WP-3: Expose canonical character read and list endpoints
- **Code-writer:** Python Developer
- **Files:** `app/schemas/character.py`, `app/api/v1/characters.py`,
  `app/factory.py`, `tests/test_character_read_api.py`,
  `tests/test_openapi.py`, `docs/api/openapi.json`.
- **Inputs:** WP-1 exposes typed `SessionStore.get_character_by_id` and
  `list_characters`; WP-2 makes those rows canonical for session-created and
  updated characters. The existing local-token dependency and OpenAPI
  regeneration workflow remain in force.
- **Outputs:** Production-wired `GET /api/v1/characters/{character_id}` and
  `GET /api/v1/characters`, typed response models, checked-in OpenAPI and API
  tests.
- **Acceptance criteria:** The item route returns the canonical backend
  `Character` shape (not a portable document), has an explicit response model,
  and maps `KeyError` to 404 `{"detail": "Character not found"}`. The collection
  route returns the named `{"characters": [...]}` envelope, deterministic
  results from all stored rows, and `{"characters": []}` when empty. Both routes
  require `require_local_token`, consume the store only through the
  `SessionStore` Protocol, and contain no SQLite access. Register the router in
  `app/factory.py`. Update the committed OpenAPI and make its drift check pass.
  T-3.1 through T-3.3 pass; no frontend file, portable-document schema or
  character-creation endpoint is added.
- **Patterns used/created:** PAT-ARCH-001 and PAT-ARCH-005 applied; PAT-ARCH-026
  boundary guidance applied. None created.

### WP-4: Verify end-to-end canonical persistence and portable boundary
- **Code-writer:** Python Developer
- **Files:** `tests/test_character_persistence_integration.py`,
  `docs/api/openapi.json`.
- **Inputs:** WP-1 through WP-3 are complete; backend portable conversion is
  provided by `app/models/character/character.py`; the existing focused suites
  exercise prompt, tool, mutation, turn, encounter and action-economy behavior.
- **Outputs:** Network-free integration and structural regression coverage for
  canonical persistence, downstream session reads, portable conversion, and
  absence of runtime `sessions.character` authority. A regenerated OpenAPI
  only if the final verification reveals stale route output.
- **Acceptance criteria:** Create a character through the real session API,
  mutate it through a production store workflow, reopen a file-backed store,
  then prove item/list API visibility and downstream `get_character` consumers
  observe the final state. Prove direct alteration of `sessions.character`
  cannot change canonical reads. Round-trip a portable document without storing
  its envelope (`format`, `formatVersion`, `revision`) in `characters.data`.
  Add a narrow text/AST assertion that runtime SQL outside the migration
  backfill does not access the legacy session character column. Verify the
  implementation diff contains no frontend-file changes. Run:
  `./venv-dnd-server/bin/python -m pytest -q tests/test_store_migration.py
  tests/test_session_character_store.py tests/test_session_character_api.py
  tests/test_character_read_api.py tests/test_mutation_store.py
  tests/test_turn_store.py tests/test_character_persistence_integration.py
  tests/test_character_wiring.py tests/test_openapi.py`; then run
  `scripts/gate.sh` for the complete Python/frontend regression evidence. T-4.1
  through T-4.4 pass.
- **Patterns used/created:** PAT-ARCH-001, PAT-ARCH-002, PAT-ARCH-005,
  PAT-ARCH-008 and PAT-ARCH-026 applied; none created.

## 4. Other Details (at most ten lines)
- **Risks:** Same-id legacy payload conflicts or rollback to stale legacy JSON; migration fails atomically on conflicts and rollback requires a pre-cutover DB backup.
- **Rollback plan:** Revert backend code and restore that backup before reopening; do not resume pre-cutover code against rows created only in the canonical tables.
- **Patterns applied/created:** PAT-ARCH-001, PAT-ARCH-002, PAT-ARCH-005, PAT-ARCH-008, proposed PAT-ARCH-026; none created or status-changed.
- **Non-goals:** frontend UI/code, portable schema changes, character-creation or character-update HTTP endpoints, relational normalization, multi-tenant/security hardening and unrelated campaign/session work.
