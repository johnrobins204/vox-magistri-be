---
id: SPEC-0044
requirement: REQ-0056
adr: null
status: draft
date: 2026-12-09
---

# Child-intent end-to-end turn resolution

## 1. Requirement

[REQ-0056](../requirements/LOG.md#req-0056). ADR: none; this is the integration
path for [ADR-0030](../adr/0030-player-turn-workflow-orchestrator.md),
[ADR-0031](../adr/0031-server-owned-action-economy.md),
[ADR-0034](../adr/0034-single-prompt-draft-turn-lifecycle.md),
[ADR-0035](../adr/0035-hybrid-rules-search-and-adjudicator-narrator-contracts.md),
and [ADR-0037](../adr/0037-shared-admin-story-transcript.md).

- One server-owned draft contains the child's prompt and one ordered, editable
  plan; guidance and preview are read-only and `commit_turn` is the only
  authoritative resolution boundary.
- Model output may propose the plan and optional rule/tool guidance, but strict
  validation and action-economy preflight own legality; unknowns fail closed.
- The successful commit atomically stores mechanics, audit, final intent and a
  complete durable Admin receipt; narration is a separate post-commit request.
- Story shows final intent and explicit narration; Admin shows interview,
  validation, receipt evidence and recoverable narration errors from the shared
  transcript.
- Retries may repeat planning, validation or narration, never committed mechanics;
  identity, revision and idempotency prevent duplicate state mutation.

## 2. Test Spec

Python tests are offline with fake inference, tools and RNG; frontend tests use
Vitest and `npm run build`. Write each package's tests before its production
change. Rejection tests count store, mutation, RNG and inference calls so
read-only paths are observable. The same prompt, draft identity and revision
must not produce a second committed turn.

### WP-1

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-1.1 | Valid fenced planner output | One strict `TurnPlanProposal` is returned with a bounded explanation, normalized D&D order and no client-owned costs/results | `tests/test_turn_plan_guide.py` |
| T-1.2 | Prose, multiple fences, extra fields, unknown step kind or mixed ruleset | A typed planning error is returned; no partial plan or caller state mutation occurs | `tests/test_turn_plan_guide.py` |
| T-1.3 | Missing/failed model and oversized intent | A readable retryable fallback is returned with an empty/unresolved proposal; no mechanics, store write or RNG call occurs | `tests/test_turn_plan_guide.py` |
| T-1.4 | Optional slash-rule lookup | Only an approved read-only lookup (`/rules`) requested by the guide may run; its bounded result is input to the one planner call | `tests/test_turn_plan_guide.py` |

### WP-2

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-2.1 | Start with intent and no plan | One active draft stores the prompt plus exactly one server-proposed plan; interview/guidance appears as Admin and commit/store-effect/RNG counts stay zero | `tests/test_turn_interview.py`, `tests/test_turn_draft_service.py` |
| T-2.2 | Start with a player-edited plan or update/reorder it | The supplied plan becomes the draft plan without replacing it with another proposal; revision advances and no planning inference reruns | `tests/test_turn_draft_service.py` |
| T-2.3 | Preview a legal whole plan | Prompt-plan shape, action economy and every slash-tool preflight run on copies; the response labels samples non-authoritative and causes no RNG, mutation or commit | `tests/test_turn_commit_workflow.py` |
| T-2.4 | Preview invalid, unknown or budget-breaking step | Validation names the step and recovery action, persists a readable Admin error, keeps the active draft editable and runs no authoritative resolver | `tests/test_turn_commit_workflow.py`, `tests/test_turn_interview.py` |
| T-2.5 | Planner/tool failure or stale revision | The error is retryable and tied to the current draft identity/revision; no draft is replaced, duplicated or committed | `tests/test_turn_draft_service.py`, `tests/test_turn_api.py` |

### WP-3

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-3.1 | Successful whole-turn commit | One durable turn transaction contains final intent, ordered plan/outcomes/tool results, resulting character/encounter/economy and the server-created audit entry | `tests/test_turn_store.py`, `tests/test_turn_commit_workflow.py` |
| T-3.2 | Durable Admin receipt | The receipt message contains the complete resolution object, stable receipt/turn identities and ids linking final intent and committed display; reload returns independent copies | `tests/test_turn_store.py`, `tests/test_message_snapshot.py` |
| T-3.3 | Replay same identity | A repeated commit returns the existing turn/receipt and creates no second rows, audit entry, effect, roll or action-economy spend | `tests/test_turn_store.py`, `tests/test_turn_commit_workflow.py` |
| T-3.4 | Receipt serialization or transaction failure | Draft, state, audit, committed turn and both transcript rows all remain unchanged and the revision stays retryable | `tests/test_turn_store.py`, `tests/test_mutation_store.py` |

### WP-4

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-4.1 | Start with a child's natural-language intent | The sole plan editor renders the returned proposed ordered steps and explanation; no second composer or plan is mounted | `frontend/src/App.turnLifecycle.test.tsx`, `frontend/src/components/Composer.test.tsx` |
| T-4.2 | Edit/reorder/add/remove step | The exact draft plan autosaves and preview sees the current editable plan, including understandable labels for action, bonus, movement and end-turn | `frontend/src/components/Composer.test.tsx`, `frontend/src/App.turnLifecycle.test.tsx` |
| T-4.3 | Invalid preview and tool/model failure | Inline step-specific errors, disposable-sample labeling and a named retry control retain prompt/plan text and allow continued editing | `frontend/src/App.turnLifecycle.test.tsx` |
| T-4.4 | Duplicate clicks while deriving, saving or validating | Start/preview/commit controls disable in flight and each operation is sent once with the latest draft identity/revision | `frontend/src/App.turnLifecycle.test.tsx` |

### WP-5

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-5.1 | Successful commit | The client commits once, exits turn mode, preserves the durable receipt and issues exactly one explicit `/narrate last-turn` message for that committed identity | `frontend/src/App.turnLifecycle.test.tsx` |
| T-5.2 | Repeated socket events or UI renders | They do not repeat commit or automatic narration for the same committed identity | `frontend/src/App.turnLifecycle.test.tsx` |
| T-5.3 | Narration success | The resulting narrative assistant row appears in Story/Narrative Chat and is linked to the committed turn, while the authoritative state is unchanged | `frontend/src/App.turnLifecycle.test.tsx`, `frontend/src/components/NarrativeLog.test.tsx` |
| T-5.4 | Narration unavailable or failed | Commit remains successful; Admin shows a retryable narration error, Retry narration resends only `/narrate last-turn`, and no commit/action-economy call is repeated | `frontend/src/App.turnLifecycle.test.tsx`, `frontend/src/components/NarrativeLog.test.tsx` |

### WP-6

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-6.1 | Durable receipt projection | Admin reconstructs full "Show your work" data from the server receipt row after reload, not only from transient React state | `frontend/src/components/NarrativeLog.test.tsx`, `frontend/src/components/AdminCard.test.tsx` |
| T-6.2 | Resolution completeness and secrecy boundary | Admin shows committed plan, ordered outcomes, tool/slash data, state result and audit; Story contains none of those rows and no hidden Admin draft/error text | `frontend/src/components/NarrativeLog.test.tsx` |
| T-6.3 | Large/missing receipt evidence | The card remains readable, collapses long JSON, and missing/unknown fields use a bounded diagnostic instead of throwing or inventing resolution data | `frontend/src/components/AdminCard.test.tsx` |
| T-6.4 | End-to-end view transition | Final intent is in Story, receipt/error is in Admin, and tab switching preserves composer/draft state without another fetch or socket | `frontend/src/App.turnLifecycle.test.tsx` |

## 3. Work Packages

### WP-1: Add the strict intent-to-plan guide boundary

- **Code-writer:** Python Developer
- **Files:** `app/schemas/turn_plan.py` (new),
  `app/intelligence/turn_plan.py` (new), `app/services/turn_plan_guide.py`
  (new), `tests/test_turn_plan_guide.py` (new).
- **Inputs:** intent is a nonblank bounded string; `TurnDraftPlan`/draft step
  variants define the one accepted plan shape; `ActionEconomyService`
  definitions and `ToolService.build_tool_guide()` are read-only references.
  The guide receives injected `inference` and an optional read-only `/rules`
  collaborator, never a store, RNG or mutator.
- **Outputs:** frozen closed models for one `TurnPlanProposal`, explanation and
  optional lookup markers; a one-fence JSON parser and a guide that may perform
  at most one bounded `/rules` lookup and one planner model call. The planner
  normalizes standard 5.5e step order but does not compute costs, rolls,
  resource balances or effects; every proposal still requires economy
  preflight. Typed fallback leaves `plan` unresolved and explains how to retry.
- **Acceptance criteria:** T-1.1–T-1.4 pass. No method in these files mutates
  draft/session state, calls attack/roll resolvers, or imports `app.deps`;
  unknown model fields and malformed/multiple fences cannot leak a partial
  plan. Bounded copied inputs and outputs are JSON serializable.
- **Patterns used/created:** PAT-ARCH-003/004/005/009/020/021/023 applied;
  no pattern created.

### WP-2: Make draft start and preview one validated guided lifecycle

- **Code-writer:** Python Developer
- **Files:** `app/services/turn_draft_service.py`,
  `app/services/turn_workflow_service.py`, `app/services/build_services.py`,
  `app/schemas/turn.py`, `app/api/v1/turn.py`,
  `tests/test_turn_draft_service.py`, `tests/test_turn_interview.py`,
  `tests/test_turn_commit_workflow.py`, `tests/test_turn_api.py`.
- **Inputs:** `TurnPlanGuideService` from WP-1 accepts an intent and returns one
  proposal/fallback; `TurnDraftService` owns the existing active revision;
  `ActionEconomyService.prepare_plan` and `ToolService.preflight` are copied,
  read-only validators. The workflow endpoint and draft transcript metadata
  are the existing structural API.
- **Outputs:** `start_draft` derives a plan only when the request contains no
  editable plan, then persists that one plan and Admin guidance on the first
  active revision. Updates preserve the client's edited plan and revision.
  Preview always performs whole-plan shape, economy and tool preflight before
  returning copied validation/guidance/disposable samples; failures are Admin
  rows and `400/409/422` responses that identify the step and retain the draft.
  Route/service wiring constructs exactly one guide from the public inference
  and tool services.
- **Acceptance criteria:** T-2.1–T-2.5 pass. Preview/start never call mutating
  tools, authoritative RNG, encounter advance, commit or narration; a planner
  failure does not create a second draft. A start/update response contains the
  current revision that the client must use for preview/commit.
- **Patterns used/created:** PAT-ARCH-001/004/005/020/021/022 applied; no
  pattern created.

### WP-3: Make the authoritative receipt complete and replay-safe

- **Code-writer:** Python Developer
- **Files:** `app/services/turn_workflow_service.py`, `app/services/repos.py`,
  `app/type_defs.py`, `app/schemas/turn.py`, `tests/test_turn_store.py`,
  `tests/test_turn_commit_workflow.py`, `tests/test_mutation_store.py`,
  `tests/test_message_snapshot.py`, `docs/api/openapi.json`.
- **Inputs:** the existing atomic `SqliteSessionStore.commit_turn` owns draft
  locking and message insertion; the workflow already prepares one whole plan,
  pending effects and authoritative copies. The store assigns the mutation
  audit id and persists the resulting character/encounter/economy.
- **Outputs:** one bounded `resolution` object in the durable receipt evidence
  containing turn/receipt identities, prompt, normalized plan, ordered
  outcomes, tool results, committed effects, remaining character/encounter/
  economy, and the persisted audit entry. The store, not the client or model,
  enriches evidence with transaction-owned ids/results before inserting the
  Admin receipt. Response models expose the same evidence. Replay returns the
  prior evidence without `INSERT`ed duplicates or fresh audit/RNG work.
- **Acceptance criteria:** T-3.1–T-3.4 pass. Every failed serialization or SQL
  operation rolls back committed turn, state, draft, audit and both messages;
  a successful receipt is sufficient for a reloaded Admin UI to show all
  authoritative work without consulting transient component state.
- **Patterns used/created:** PAT-ARCH-001/002/008/018/020/021/022 applied;
  no pattern created.

### WP-4: Render and edit the guided plan in the one turn composer

- **Code-writer:** React Developer
- **Files:** `frontend/src/App.tsx`, `frontend/src/components/Composer.tsx`,
  `frontend/src/lib/api.ts`, `frontend/src/App.turnLifecycle.test.tsx`,
  `frontend/src/components/Composer.test.tsx`.
- **Inputs:** `startTurnDraft` returns one current server draft with a proposed
  `plan`, `previewTurnDraft` returns validation/guidance/samples, and update
  operations return the revision to retain. `Composer` is the only prompt and
  plan surface; `meta.kind` remains server-owned.
- **Outputs:** adopt the returned proposed plan on Start, keep prompt and plan
  editable, show a concise ordered-step summary with action-economy labels, and
  surface step-specific errors, derivation fallback, save retry and non-
  authoritative preview status inline. Continue exact-text autosave and reject
  implicit Enter/form commit. Disable Start/Preview/Commit/Retry only for the
  operation in flight.
- **Acceptance criteria:** T-4.1–T-4.4 pass and `npm run build` succeeds. There
  remains exactly one textarea and one plan; edits do not silently request a
  replacement plan, and failures keep all local and server draft references
  usable. No store, model, slash-text classifier or commit decision is added
  to React.
- **Patterns used/created:** PAT-ARCH-016/020/022 applied; no pattern created.

### WP-5: Orchestrate one explicit post-commit narration

- **Code-writer:** React Developer
- **Files:** `frontend/src/App.tsx`, `frontend/src/components/NarrativeLog.tsx`,
  `frontend/src/App.turnLifecycle.test.tsx`,
  `frontend/src/components/NarrativeLog.test.tsx`.
- **Inputs:** a successful `commitTurnDraft` response has `committed: true`,
  durable receipt/turn identities and `narration: null`; the existing open
  session socket accepts `/narrate last-turn` and returns shared Admin/Story
  rows. Narration is display state and may fail after commit.
- **Outputs:** after each distinct successful commit identity, exit turn mode,
  retain the receipt and enqueue at most one explicit `/narrate last-turn`
  request. Track that request by receipt identity, not display render count.
  A named Retry narration action in Admin may enqueue only that slash command.
  If the socket is unavailable, show an Admin retry state; never call
  `commitTurnDraft`, draft restart or mechanics from a narration handler.
- **Acceptance criteria:** T-5.1–T-5.4 pass. The committed turn is resolved
  exactly once, repeated mount/events cannot recommit or auto-narrate, and
  successful narration appears only in Story. A narration failure preserves
  the receipt, prompt edit state and authoritative response bytes.
- **Patterns used/created:** PAT-ARCH-003/015/020/022/023 and the
  ADR-0037-refined commit/display boundary applied; no pattern created.

### WP-6: Render durable receipts as complete Admin "show your work"

- **Code-writer:** React Developer
- **Files:** `frontend/src/components/AdminCard.tsx`,
  `frontend/src/components/NarrativeLog.tsx`,
  `frontend/src/components/AdminCard.test.tsx` (new),
  `frontend/src/components/NarrativeLog.test.tsx`,
  `frontend/src/App.turnLifecycle.test.tsx`, `frontend/src/styles/playboard.css`.
- **Inputs:** every receipt is an Admin assistant message with
  `meta.receipt=true`, stable `turn_identity` and `meta.evidence.resolution`;
  final intent and narration are server-marked narrative rows. The message
  list survives reload and is the sole source for durable rendering.
- **Outputs:** `AdminCard` renders a readable receipt summary plus a collapsible,
  syntax-safe JSON "Show your work" block for the complete resolution. Use the
  transient commit response only as an immediate fallback for a receipt row
  not yet present in the snapshot; never merge it into or mutate the stored
  evidence. Keep retry/error controls Admin-only and Story's projection empty
  of receipt/mechanics/interview rows.
- **Acceptance criteria:** T-6.1–T-6.4 pass. Reloaded receipts and current
  receipts render identically, malformed optional display data cannot blank
  the log, switching projections causes no fetch/socket/rewrite, and the
  complete durable evidence remains available to an adult in Admin.
- **Patterns used/created:** PAT-ARCH-001/010/013/014/016/022 applied; no
  pattern created.

## 4. Other Details (at most ten lines)
- **Risks:** model or tool failure is contained by strict fallback and copied preflight, leaving an editable draft with no authoritative side effect.
- **Risks:** post-commit narration could look like recommit; identity-keyed controls/tests invoke no mechanic.
- **Rollback plan:** disable guide injection and narration enqueue, retain manual PlanEditor/preview, and keep additive receipt evidence readable.
- **Patterns applied/created:** PAT-ARCH-020/021/022/023 are the fast path, with PAT-ARCH-001/003/004/005/008/013/015/016/018; none created or changed.
- **Scope/assumptions:** D&D 5.5e action-economy and committed-turn storage exist; narration uses `/narrate last-turn`.
- **Non-goals:** new ADR/rule engine/catalog, model-driven character mutation, second transcript/composer, server-filtered projections, multiplayer concurrency or homebrew.
