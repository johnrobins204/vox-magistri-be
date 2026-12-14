---
id: SPEC-0075
requirement: REQ-0084
adr: ADR-0057
status: draft
date: 2026-12-13
---

# Registered ephemeral inference workflows

## 1. Requirement

[REQ-0084](../requirements/LOG.md#req-0084); the current generated row is the
known interview-spec mismatch being reconciled in place. The normative
architecture direction for this spec is captured by
[ADR-0057](../adr/0057-registered-ephemeral-inference-workflows.md).

- Production inference has one service-owned Ollama provider fixed to
  `llama3.1:8b` and exactly one typed submission boundary; no caller selects a
  model or constructs a provider.
- Composition is closed: declarations name only registered, coded Python steps
  with Pydantic contracts; 1-3 generations and 0-3 retries per LLM step are
  validated, with defaults 1 and 0.
- One FIFO worker runs at most one item with at most three waiting; workflow
  state is ephemeral, commits atomically, and has no resume/checkpoint API.
- Trace and token events are available for debugging, while retained debug and
  operations logs expire after seven days or at 1 GB total, whichever is first.
- Migrate one-call call-response paths first, complex paths second, `/rules`
  last; retain structural guards for every required architectural constraint.

## 2. Test Spec

Run focused offline tests with fake clients, queues, clocks and stores; no Ollama
or network is required. Observable tests may inspect code structure for
architectural bans, but behavior tests must exercise the production wiring.

### WP-1

| ID    | What is exercised                      | Expected observable outcome                                                                                                                                                                                                                                                                        | Target file                                                                                                |
| ----- | -------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- |
| T-1.1 | Typed registry and closed declarations | Registered coded steps require named Pydantic input/output contracts; duplicate, unknown, dynamic and client-supplied steps are rejected                                                                                                                                                           | `tests/test_inference_workflows.py`                                                                        |
| T-1.2 | Generation/retry bounds                | A declaration accepts 1-3 sequential generations and 0-3 retries per LLM step; omitted values become 1 and 0; every out-of-range value fails before enqueue                                                                                                                                        | `tests/test_inference_workflows.py`                                                                        |
| T-1.3 | Common trace and delivery              | Every step/generation/attempt emits the same trace fields, including workflow, step, generation, attempt, state, timing and normalized error data; REST SSE and WebSocket subscribers receive the redacted trace before the terminal event, while prompt/output bodies are absent                  | `tests/test_inference_workflows.py`, `tests/test_inference_streaming.py`                                   |
| T-1.4 | Fixed public submission boundary       | Production plain-chat entry points use the one public workflow submission method, with one private `OllamaClient` fixed to `llama3.1:8b`; direct provider, executor, model-selection and parallel message/store-enqueue paths outside the owner fail structural and spy-based checks               | `tests/test_inference_architecture.py`, `tests/test_messages_helper.py`                                    |
| T-1.5 | FIFO and cap                           | A deterministic worker proves one active item, FIFO order and capacity three; the fourth waiting submission is rejected without starting                                                                                                                                                           | `tests/test_inference_workflows.py`                                                                        |
| T-1.6 | Ephemeral atomic execution             | Retries and failures between steps create no durable workflow state or partial message change; success atomically creates or revises the reply and completes its user message in one store transaction; injected commit failure rolls both back; no resume/checkpoint operation exists             | `tests/test_inference_workflows.py`, `tests/test_repos_sessions_messages.py`                               |
| T-1.7 | Structural guard                       | Named AST/text checks enforce provider ownership, the one public submission surface, fixed model, closed registry, bounds, queue cap, subscription trace shape, atomic reply-plus-status commit and absence of resume/workflow persistence surfaces or transport bypasses                          | `tests/test_inference_architecture.py`                                                                     |
| T-1.8 | Plain chat proof and terminal ordering | Production-wired REST and WebSocket plain chat enter the same registry/executor, make one fake Ollama call, deliver trace/token events and persist exactly one completed assistant reply; terminal delivery occurs only after the atomic store commit and late subscribers observe committed state | `tests/test_inference_reply.py`, `tests/test_inference_streaming.py`, `tests/test_websocket.py`            |
| T-1.9 | Submission race and bypass resistance  | Concurrent duplicate submissions with one client message id create one user row and one queued workflow across REST/shared-helper/WebSocket paths; an injected queue or store race cannot create an untracked executable job, duplicate reply, or completed source without its reply               | `tests/test_messages_helper.py`, `tests/test_session_messages.py`, `tests/test_repos_sessions_messages.py` |

### WP-2

| ID    | What is exercised                 | Expected observable outcome                                                                                                                                             | Target file                            |
| ----- | --------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------- |
| T-2.1 | Debug stream                      | Token and common-trace events are available to existing REST SSE/WebSocket subscribers without becoming durable workflow state or a replay API                          | `tests/test_inference_streaming.py`    |
| T-2.2 | Retention by age                  | Fake-clock pruning removes debug/operations files older than seven days while retaining newer files                                                                     | `tests/test_logging_consistency.py`    |
| T-2.3 | Retention by size                 | Pruning keeps combined retained debug/operations data at or below 1 GB and stops at the older-file boundary needed to remain under the cap                              | `tests/test_logging_consistency.py`    |
| T-2.4 | Remaining call-response migration | Each migrated one-generation path submits a registered workflow through the single boundary and preserves its prior public result, error and metadata contract          | `tests/test_inference_workflows.py`    |
| T-2.5 | No direct model call              | AST checks find no provider or `.generate` call in migrated call-response callers; excluded `/rules` and complex paths remain explicitly inventoried for later packages | `tests/test_inference_architecture.py` |

### WP-3

| ID    | What is exercised            | Expected observable outcome                                                                                                                                          | Target file                            |
| ----- | ---------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------- |
| T-3.1 | Complex composition          | Adjudication/narration and other inventoried multi-step paths declare only registered coded steps and execute their generations sequentially with shared trace/state | `tests/test_adjudication_workflow.py`  |
| T-3.2 | Bounded retries and fallback | Each LLM step consumes no more than configured retries, then follows the workflow's existing typed fallback/error behavior; no partial output is committed           | `tests/test_adjudication_workflow.py`  |
| T-3.3 | Atomic complex commit        | A failed final step or cancelled complex workflow produces no adjudication/narration partial store effects; a success commits the complete durable result once       | `tests/test_turn_workflow.py`          |
| T-3.4 | Complex callers              | Named complex callers have no direct provider/model method calls and retain current production callers and observable response metadata                              | `tests/test_inference_architecture.py` |

### WP-4

| ID    | What is exercised        | Expected observable outcome                                                                                                                                       | Target file                                                                                      |
| ----- | ------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------ |
| T-4.1 | Rules migration last     | `/rules` keeps deterministic hit behavior, query expansion, training fallback and source metadata while entering LLM work only through the workflow boundary      | `tests/test_rules_tool.py`                                                                       |
| T-4.2 | Rules bounds and trace   | Rules LLM steps obey generation/retry bounds and share the common trace without exposing prompts or authoritative intermediate output in retained logs            | `tests/test_rules_tool.py`                                                                       |
| T-4.3 | Final boundary inventory | No production caller outside the inference service owns a client, selects a model, calls a raw transport or invokes an excluded unregistered step                 | `tests/test_inference_architecture.py`                                                           |
| T-4.4 | Final gate behavior      | Existing tool, inference, streaming, prompt, logging and API tests pass with the production wiring, proving migration completion rather than helper-only coverage | `tests/test_inference_reply.py`, `tests/test_inference_streaming.py`, `tests/test_rules_tool.py` |

## 3. Work Packages

### WP-1: Establish the closed inference core and prove plain chat

- **Code-writer:** Python Developer
- **Files:** `app/config.py`; `settings.json`;
  `app/intelligence/client.py`; `app/services/inference_service.py`;
  `app/services/messages.py`; `app/services/build_services.py`;
  `app/type_defs.py`; the named `app/services/repos.py` store surface (the
  active equivalent in this checkout is `app/repos/__init__.py`);
  `app/repos/__init__.py`; `app/repos/messages.py`; `app/repos/db.py`;
  `app/api/v1/session.py`; `app/api/v1/ws.py`; new
  `app/intelligence/workflows/__init__.py`; new
  `app/intelligence/workflows/contracts.py`, `registry.py`, and `executor.py`;
  `docs/adr/0057-registered-ephemeral-inference-workflows.md`;
  `docs/patterns/architecture/PAT-ARCH-029-registered-ephemeral-inference-workflows.md`;
  `docs/patterns/INDEX.md`; `tests/test_inference_workflows.py`;
  `tests/test_inference_architecture.py`; `tests/test_inference_reply.py`;
  `tests/test_inference_streaming.py`; `tests/test_messages_helper.py`;
  `tests/test_session_messages.py`; `tests/test_repos_sessions_messages.py`;
  `tests/test_websocket.py`.
- **Inputs:** The service owns the raw Ollama client, FIFO worker and
  subscription registry; REST and WebSocket submit plain chat through
  `app/services/messages.py`; `SessionStore` and the composed SQLite repository
  own message writes; PAT-ARCH-004 and PAT-ARCH-015 supply provider and
  streaming ownership. Existing plain-chat prompt construction and reply
  metadata are the behavior to preserve. Explicit human approval in this
  revision authorizes treating ADR-0057 and PAT-ARCH-029 as already approved
  and setting their metadata/INDEX entries to `accepted`; no further approval
  gate is required.
- **Outputs:** Typed, validated workflow and trace contracts; a closed registry of
  coded step classes/functions; a sequential executor; one public
  `OllamaInferenceService` message/workflow submission boundary; protocol and
  transport wiring for the trace subscription; a store transaction that
  atomically writes or revises the reply and completes the source message; a
  race-safe idempotent submission surface used by REST and WebSocket; fixed
  `llama3.1:8b` configuration with no caller override; queue capacity three;
  ephemeral active state; accepted ADR/pattern metadata; no resume/checkpoint
  surfaces; structural/race guards; and migration of production plain chat as
  the first proof, without migrating later-package paths.
- **Acceptance criteria:** All T-1.1 through T-1.9 pass. A declaration names only
  registry entries and validates 1-3 generations (default 1); each LLM step
  validates 0-3 retries (default 0). Every generation attempt records the common
  redacted trace, and both existing transports deliver that trace from the
  service subscription before terminal delivery. `OllamaClient` exists only
  inside the inference service, REST/shared-helper/WebSocket plain chat reaches
  it only through the one typed submission method, and no production call can
  override `llama3.1:8b` or bypass the registry/executor/store commit. Concurrent
  idempotent submissions produce one user row and one queued job. The worker has
  one active job plus three FIFO waiting slots and rejects excess work. Failed,
  cancelled and retrying jobs retain workflow state only in memory and make no
  durable partial reply/status change; the final repository operation inserts
  or revises exactly one linked reply and marks the source completed in one
  transaction, so rollback, failure and terminal-subscriber races cannot expose
  one without the other. No checkpoint/resume persistence or route exists.
  Plain chat preserves its existing REST/WebSocket observables and reply
  metadata. The ADR and pattern may be marked accepted without additional
  human confirmation; no WP-2, WP-3 or WP-4 migration work is started.
- **Patterns used/created:** PAT-ARCH-004 and PAT-ARCH-015 (accepted) applied;
  PAT-ARCH-029 (human-approved as `accepted` for this implementation) applied;
  PAT-SPEC-001 applied; none created.

### WP-2: Add debug delivery, bounded retention and remaining call-response paths

- **Code-writer:** Python Developer
- **Files:** `app/services/inference_service.py`; `app/services/logger.py`;
  `app/intelligence/tools/monster.py`; `app/intelligence/tools/narrate.py`;
  `app/services/turn/turn_plan_guide.py`; `tests/test_inference_streaming.py`;
  `tests/test_logging_consistency.py`; `tests/test_inference_workflows.py`;
  `tests/test_inference_architecture.py`.
- **Inputs:** WP-1's registry, contracts, executor, one public submission method,
  fixed provider, common trace and production plain-chat proof are present.
  Existing call-response results, metadata and subscriber behavior are the
  compatibility baseline. `/rules`, adjudication and multi-generation narration
  are deliberately excluded from this package.
- **Outputs:** Common trace and token debug events delivered through the existing
  subscriber channels; no replay/resume store; retention pruning for debug and
  operations logs by the stricter of seven days or 1 GB combined; registered
  migrations for the remaining named one-generation paths; and an updated
  structural inventory that explicitly leaves later paths untouched.
- **Acceptance criteria:** All T-2.1 through T-2.5 pass. Debug events are
  subscribe-only and never form durable workflow state. Combined retained files
  stay at or below 1 GB, and expired files are removed once older than seven
  days. Every in-scope one-generation caller submits a registered workflow and
  preserves its existing response, error, fallback and metadata behavior.
  Structural tests reject direct provider/model calls in these callers while
  allowing the named, dated exclusions for WP-3 and WP-4.
- **Patterns used/created:** PAT-ARCH-015 (accepted), PAT-ARCH-029 (proposed),
  PAT-CODE-001 (accepted) and PAT-SPEC-001 applied; none created.

### WP-3: Migrate complex adjudication and narration workflows

- **Code-writer:** Python Developer
- **Files:** `app/services/inference_service.py`;
  `app/services/adjudication_pipeline.py`; `app/intelligence/tools/narrate.py`;
  `app/services/turn/turn_plan_guide.py`; relevant existing workflow registrants
  under `app/intelligence/workflows/`; `tests/test_adjudication_workflow.py`;
  `tests/test_turn_workflow.py`; `tests/test_inference_architecture.py`.
- **Inputs:** WP-1 provides the closed executor, typed state, trace, retries,
  FIFO/atomic semantics and guards. WP-2 provides debug delivery and retention.
  Current adjudication/narration fallback behavior and public turn response are
  the behavioral baseline. `/rules` remains explicitly out of scope.
- **Outputs:** Registered coded steps for adjudication/narration and any
  multi-generation turn-guide composition; sequential typed handoff; per-step
  retry/fallback policy; one complete atomic durable result; removal of direct
  `.generate` use from complex production callers; and focused tests for
  cancellation, retry exhaustion and final-commit failure.
- **Acceptance criteria:** All T-3.1 through T-3.4 pass. Complex workflows use
  only registry entries, perform no more than three sequential generations, and
  carry typed intermediate state solely in memory. Retry exhaustion preserves
  current typed fallback/error semantics. Failure or cancellation before the
  final step writes no partial adjudication, narration or turn outcome; success
  performs one atomic commit. Existing production turn entry points call the
  migrated workflow rather than test-only helpers.
- **Patterns used/created:** PAT-ARCH-004 and PAT-ARCH-015 (accepted),
  PAT-ARCH-029 (proposed) and PAT-SPEC-001 applied; none created.

### WP-4: Migrate rules lookup last and close the boundary inventory

- **Code-writer:** Python Developer
- **Files:** `app/intelligence/tools/rules.py`;
  `app/intelligence/workflows/`; `app/services/inference_service.py`;
  `tests/test_rules_tool.py`; `tests/test_inference_architecture.py`;
  `tests/test_inference_reply.py`; `tests/test_inference_streaming.py`.
- **Inputs:** WP-1 through WP-3 are complete: the sole workflow boundary,
  typed/registered executor, queue, trace, debug/retention behavior, call-response
  migration and complex migration are in production. Current `/rules`
  deterministic hits, expansion, training fallback and source metadata are the
  compatibility baseline.
- **Outputs:** Registered `/rules` LLM steps for query expansion/training fallback;
  no change to deterministic catalog selection; direct use of the common
  inference boundary; shared trace and bounded retries; removal of all remaining
  migration exclusions; and a final guard over the production inventory.
- **Acceptance criteria:** All T-4.1 through T-4.4 pass. A deterministic rules hit
  remains LLM-free. Only misses/fallbacks use registered `/rules` steps, retain
  existing response and source metadata, and obey generation/retry limits. No
  prompt or authoritative intermediate rules state is retained as logs or
  replay input. The final AST/integration inventory finds one fixed provider,
  one public inference submission boundary, no raw model calls in callers, no
  extra registry route, and no resume/checkpoint API. `/rules` completes only
  after all prior migration groups are green.
- **Patterns used/created:** PAT-ARCH-004, PAT-ARCH-009 and PAT-ARCH-015
  (accepted); PAT-ARCH-029 (proposed); PAT-SPEC-001 applied; none created.

## 4. Other Details (at most ten lines)

- **Risks:** Queue rejection changes overload behavior; atomic-commit adapters
  must be characterized across current store writes, and retention clocks/filesystem errors must be fail-safe.
- **Rollback plan:** Revert each package independently in reverse order, restore
  its caller and guard inventory, and do not relax proposed PAT-ARCH-029/ADR-0057
  requirements.
- **Patterns applied/created:** PAT-ARCH-004/015 (accepted), PAT-SPEC-001
  (applied), PAT-CODE-001 and PAT-ARCH-009 (accepted); PAT-ARCH-029 remains
  proposed; no pattern IDs created or status changed.
- **Non-goals:** User-authored DSLs, dynamic steps, multiple providers/models,
  distributed scaling, resume/replay, production-hardening claims, frontend
  changes, backlog mutation, or acceptance of ADR-0057/PAT-ARCH-029.
