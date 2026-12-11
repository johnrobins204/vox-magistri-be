---
id: SPEC-0054
requirement: REQ-0067
adr: ADR-0046
status: draft
date: 2026-12-11
---

# Reconciled hygiene modernization

## 1. Requirement

[REQ-0067](../requirements/LOG.md#req-0067). Architecture decision:
[ADR-0046](../adr/0046-reconciled-hygiene-modernization.md).

- Deliver only current, evidenced residuals; do not restart the cleanup owned by
  REQ-0012 or the service/store remediation owned by REQ-0062.
- REQ-0023 owns the named Pydantic v1 migration; this spec supplies delivery
  evidence and MUST NOT create a second migration design.
- Use `VOX_MAGISTRI_` for process configuration. Nested names retain `__`:
  for example `VOX_MAGISTRI_OLLAMA__MODEL`; unrelated and unprefixed variables
  are not settings.
- Preserve REQ-0039 behavior and PAT-ARCH-002/018/020/021/022/023 ownership.
  Lifespan work MUST not decide the service placement still owned by REQ-0066.
- Apply PAT-SPEC-001 and PAT-ARCH-005 unchanged. Add tests or inventories before
  removal; uncertain live surfaces are recorded rather than deleted.

## 2. Test Spec

Run Python tests offline with in-memory stores and fakes. Structural rules target
only the named paths and syntax in each package. Behavioral tests observe route,
configuration, serialization, lifecycle or transaction outcomes rather than
implementation choices. Each package adds or strengthens its tests before the
corresponding production edit.

### WP-1

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-1.1 | Inventory imports, shell callers and tracked references for the four orphan candidates | The current evidence distinguishes dead artifacts from references that are only historical prose; no live runtime caller is found | `tests/test_cleanup_surfaces.py` |
| T-1.2 | Check exact named artifact absences | `corpus.txt`, `pack_py.sh`, `app/intelligence/pack_py.sh` and `app/intelligence/quest_guide.py` are absent from the checkout and cannot be imported | `tests/test_cleanup_surfaces.py` |
| T-1.3 | Characterize current canonical cleanup | Existing canonical mutation, workflow, parser and store guards remain green after artifact removal | `tests/test_cleanup_surfaces.py`, `tests/test_patterns.py` |

### WP-2

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-2.1 | Override nested JSON settings with only namespaced environment keys | `VOX_MAGISTRI_OLLAMA__MODEL` and `VOX_MAGISTRI_DATABASE__URL` override the matching values | `tests/test_config.py` |
| T-2.2 | Present `OLLAMA__MODEL`, `PATH`, `DND_HOST` and an unrelated key alongside a valid prefixed override | Only the `VOX_MAGISTRI_` value is interpreted; no foreign or legacy key becomes a setting | `tests/test_config.py` |
| T-2.3 | Parse CLI defaults and logging configuration | Server host/port and log directory come from the typed settings unless explicit `--host`/`--port` arguments win; legacy `DND_*` names do not affect them | `tests/test_main_wiring.py` |
| T-2.4 | Document and verify the migration vocabulary | README examples use the prefix and double-underscore separator, with no `DND_HOST`, `DND_PORT` or unprefixed override example left | `tests/test_config.py`, `README.md` |

### WP-3

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-3.1 | AST scan `app/schemas/v1.py`, `app/api/v1/session.py` and `app/config.py` | No `class Config`, `orm_mode`, `schema_extra` key or `.dict()` call remains in those files | `tests/test_pydantic_v2_surfaces.py` |
| T-3.2 | Build and serialize the affected message, intelligence, snapshot and namespace models | Required/default fields, UTC/error/session payloads and OpenAPI examples remain byte-compatible at the observable contract boundary | `tests/test_pydantic_v2_surfaces.py`, `tests/test_session_messages.py`, `tests/test_openapi_snapshot.py` |
| T-3.3 | Import/build affected modules with warnings recorded | No Pydantic v2 migration warning is emitted and the checked-in OpenAPI snapshot has no drift | `tests/test_pydantic_v2_surfaces.py`, `tests/test_openapi_snapshot.py` |

### WP-4

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-4.1 | Search `app/factory.py` for lifecycle registration | Exactly one lifespan handler is supplied to `FastAPI`; no `on_event` decorator or event-hook registration remains | `tests/test_factory_lifespan.py` |
| T-4.2 | Enter and exit the application lifespan with a fake inference service | Startup reaches the existing startup log/check boundary; shutdown awaits the service once and returns normally | `tests/test_factory_lifespan.py` |
| T-4.3 | Make the fake shutdown raise | The lifespan boundary logs the failure and still exits without crashing startup/shutdown behavior | `tests/test_factory_lifespan.py` |
| T-4.4 | Exercise existing routes across `TestClient` startup/shutdown | Session, inference and tool route smoke behavior is unchanged and service wiring remains available during the app lifespan | `tests/test_factory_lifespan.py`, `tests/test_session_rest.py` |

### WP-5

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-5.1 | Map every public core behavior in `repos.py`, `messages.py`, `game_mutation_service.py` and `turn_workflow_service.py` to a current test | The audit report names existing evidence or one net-new focused test for fresh copies, unknown ids, transaction/error mapping, enqueue/correction lifecycle, mutation audit/copy-only behavior and turn commit/draft outcomes | `docs/reviews/REQ-0067-core-audit.md`, named existing suites |
| T-5.2 | Exercise any gap found in the store or message helper core | The exact uncovered behavior is characterized, including failure or full-queue branches, without duplicating an existing assertion | `tests/test_sqlite_store.py`, `tests/test_messages_helper.py`, `tests/test_messages_corrections.py` |
| T-5.3 | Exercise any gap found in mutation or workflow core | A typed mutation remains copy-only before one audited commit, error mapping stays stable, and draft/commit lifecycle outcomes stay owned by the existing services | `tests/test_game_mutation_service.py`, `tests/test_turn_workflow_service.py`, `tests/test_turn_commit_workflow.py` |
| T-5.4 | Inspect the test suite and overlap ownership | Every gap is linked to REQ-0011/0012/0023/0039/0062/0066 where already owned; the test suite has no new duplicate characterization and the audit records stop/retain decisions | `docs/reviews/REQ-0067-core-audit.md`, `tests/test_code_habits_inventory.py`, `tests/test_cleanup_surfaces.py` |
| T-5.5 | Run the complete gate after audit closure | All Python, lint, format and frontend checks pass; an audit with an unresolved core failure is not accepted as complete | `scripts/gate.sh` |

## 3. Work Packages

### WP-1: Remove proven orphaned artifacts
- **Code-writer:** Python Developer
- **Files:** `tests/test_cleanup_surfaces.py`,
  `tests/test_patterns.py`, `corpus.txt`, `pack_py.sh`,
  `app/intelligence/pack_py.sh`, `app/intelligence/quest_guide.py`.
- **Inputs:** ADR-0046 identifies these four residual candidates; the current
  `tests/test_cleanup_surfaces.py` and `tests/test_code_habits_inventory.py`
  encode REQ-0062 ownership; Python source under `app/` is available for caller
  checks. Historical requirement/spec prose is not a runtime caller.
- **Outputs:** A named inventory/absence guard followed in the same package by
  deletion of only the four proven-orphan paths. Existing canonical cleanup
  guards are retained; any candidate that gains a live runtime caller blocks
  deletion and is recorded with its owner.
- **Acceptance criteria:** T-1.1–T-1.3 pass. No alias, active quest model,
  prompt feature, store method or REQ-0039 behavior is removed. There is no
  replacement archive script or compatibility stub. A live import/call stops
  this package instead of forcing deletion.
- **Patterns used/created:** PAT-SPEC-001 applied; PAT-ARCH-002/018/020/021/022/023
  remain unchanged; none created.

### WP-2: Namespace process configuration
- **Code-writer:** Python Developer
- **Files:** `app/config.py`, `app/main.py`, `tests/test_config.py`,
  `tests/test_main_wiring.py`, `tests/test_about_api.py`, `README.md`.
- **Inputs:** Settings are loaded from `settings.json` through typed namespaces;
  the prefix is exactly `VOX_MAGISTRI_`; nested fields use one `__` separator.
  Explicit CLI host/port arguments remain higher priority than environment
  defaults. `get_settings.cache_clear()` is used by tests that change variables.
- **Outputs:** Environment parsing accepts only the app prefix, strips it
  before resolving namespace/field names, retains case-insensitive nested
  lookup, and ignores all unprefixed process variables. `main.py` obtains server
  and logging defaults from typed settings rather than `DND_*`. Documentation
  uses the namespaced form.
- **Acceptance criteria:** T-2.1–T-2.4 pass. Invalid or foreign process values do
  not enter candidate settings; explicit CLI arguments still win; database,
  seeding, reload, no-tools and debug behavior are unchanged. Invalid typed
  settings continue to fail validation rather than being silently coerced.
- **Patterns used/created:** PAT-SPEC-001 for characterization; PAT-ARCH-005 for
  typed configuration boundaries; none created.

### WP-3: Complete the Pydantic v2 migration
- **Code-writer:** Python Developer
- **Files:** `app/schemas/v1.py`, `app/api/v1/session.py`, `app/config.py`,
  `tests/test_pydantic_v2_surfaces.py`, `tests/test_session_messages.py`,
  `tests/test_openapi_snapshot.py`, `docs/api/openapi.json`.
- **Inputs:** `ConfigDict` is already used in nearby models; the required v2
  equivalents are `model_config`, `json_schema_extra`, `from_attributes=True`
  only where object attribute access is actually needed, and `model_dump()`.
  Current public response shapes and the checked-in OpenAPI document are the
  behavioral baseline.
- **Outputs:** All remaining v1 config blocks and calls in the named files are
  converted, with schema examples preserved and namespace dictionaries dumped
  via v2. Add an exact named-scope AST guard and warning/contract assertions.
  Update the OpenAPI snapshot only if an intentional equivalent schema spelling
  requires it; public route behavior MUST not change.
- **Acceptance criteria:** T-3.1–T-3.3 pass. No v1 syntax remains in the three
  target files, no touched-file Pydantic migration warning is emitted, REST/WS
  field values remain equivalent, and PAT-ARCH-005 API UTC/error/input-limit
  rules are unchanged. REQ-0010 error-shape work is not expanded into this
  package.
- **Patterns used/created:** PAT-ARCH-005 applied unchanged; PAT-SPEC-001
  applied to the exact syntax inventory; none created.

### WP-4: Replace FastAPI event hooks with lifespan
- **Code-writer:** Python Developer
- **Files:** `app/factory.py`, `tests/test_factory_lifespan.py`,
  `tests/test_session_rest.py`.
- **Inputs:** Current startup only checks/logs inference model availability and
  current shutdown only awaits inference shutdown with a logged fail-soft
  exception boundary. `create_app(services=...)` is the public construction
  shape. The REQ-0066 implementation state must be read at execution time; this
  package owns registration syntax, not service registry location.
- **Outputs:** One FastAPI lifespan context manager performs the same startup
  check, yields application operation, and performs the same shutdown
  delegation. It accommodates the collaborator form selected by REQ-0066 if
  that work has landed, but does not move services, add dependencies or change
  route providers. Add structural and lifecycle tests first.
- **Acceptance criteria:** T-4.1–T-4.4 pass. There is exactly one lifespan
  registration and no `on_event`; startup and shutdown retain the prior
  observable behavior; shutdown failures remain logged and non-crashing;
  routes see services throughout the lifespan. If REQ-0066 has unresolved
  ownership, execution pauses and records the conflict rather than choosing a
  competing `app.state`, dependency or global-service design.
- **Patterns used/created:** PAT-SPEC-001 and PAT-ARCH-005 applied unchanged;
  no pattern created.

### WP-5: Audit and close missing core before delivery
- **Code-writer:** Python Developer
- **Files:** `docs/reviews/REQ-0067-core-audit.md` (new),
  `tests/test_sqlite_store.py`, `tests/test_messages_helper.py`,
  `tests/test_messages_corrections.py`, `tests/test_game_mutation_service.py`,
  `tests/test_turn_workflow_service.py`, `tests/test_turn_commit_workflow.py`,
  `tests/test_code_habits_inventory.py`, `tests/test_cleanup_surfaces.py`,
  plus only the production file named by a proven failing characterization.
- **Inputs:** Use current source and existing tests for
  `app/services/repos.py`, `app/services/messages.py`,
  `app/services/game_mutation_service.py` and
  `app/services/turn_workflow_service.py`; use `docs/reviews/REQ-0062-code-habits-baseline.md`,
  SPEC-0047 and SPEC-0049 as overlap evidence. REQ-0062 alias/typing/extraction
  work and REQ-0066 service placement are already owned and are not redesigned.
- **Outputs:** A behavior-to-test matrix with each hotspot's public core,
  existing test evidence, owner requirement and uncovered delta. Add tests only
  for gaps, beginning with the tests; apply a production fix only when a
  focused test proves missing observable core. The matrix explicitly records
  "retained, owned elsewhere" decisions and rejects duplicate assertions.
- **Acceptance criteria:** T-5.1–T-5.5 pass. The matrix covers repository fresh
  copies/unknown-id/atomic outcomes, shared message idempotency/meta/queue/
  snapshot/correction/regeneration outcomes, typed mutation preparation/commit/
  audit/error outcomes, and workflow draft/commit/display/rollback outcomes.
  Every new production edit has a named failing-before test. Missing or failed
  core is fixed or blocks feature delivery; aliases, Protocol conversions,
  service ownership and unrelated coverage remain with their existing owner.
- **Patterns used/created:** PAT-SPEC-001 and PAT-ARCH-001/002/018/020/021/022/023
  applied unchanged; none created.

## 4. Other Details (at most ten lines)
- **Risks:** Prefix adoption changes legacy deployments; deletion can expose an
  untracked external caller; lifecycle conversion can double shutdown if REQ-0066 wiring is merged concurrently.
- **Rollback plan:** Revert one package at a time, restore the exact artifact or
  syntax inventory, and revert the environment/lifespan change independently.
- **Patterns applied/created:** Accepted PAT-SPEC-001 and PAT-ARCH-005; no
  pattern changes or new patterns.
- **Non-goals:** Feature work, REQ-0039 active-hero behavior, REQ-0066 service
  ownership, fresh REQ-0062 remediation, schema/API redesign, storage redesign,
  frontend behavior, production hardening or a repository-wide cleanup sweep.
