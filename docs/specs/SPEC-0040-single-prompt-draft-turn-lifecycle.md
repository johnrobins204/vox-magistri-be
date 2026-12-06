---
id: SPEC-0040
requirement: REQ-0052
adr: ADR-0034
status: accepted
date: 2026-12-06
---

# Single-prompt draft turn lifecycle

## 1. Requirement

[REQ-0052](../requirements/LOG.md#req-0052). ADR:
[ADR-0034](../adr/0034-single-prompt-draft-turn-lifecycle.md) (accepted).

- Gameplay has exactly one prompt composer and one output screen; the
  `PlayerTurnPanel` and separate visible free-chat workspace are removed.
- The server owns a revision-bearing draft. `start_turn` is the workflow entry,
  updates and preview are read-only, and only explicit `commit_turn` changes game
  state or creates an immutable committed turn.
- Commit dispatch is owned by proposed
  [PAT-ARCH-020](../patterns/architecture/PAT-ARCH-020-player-turn-workflow.md);
  legality/economy is owned by proposed
  [PAT-ARCH-021](../patterns/architecture/PAT-ARCH-021-server-owned-action-economy.md);
  draft lifetime is owned by proposed
  [PAT-ARCH-022](../patterns/architecture/PAT-ARCH-022-single-prompt-draft-turn-lifecycle.md).
- Draft persistence and the committed turn/effects/audit use one atomic store
  transaction. Narration is post-commit display state, not part of that transaction.
- The accepted editable model is prompt text plus the server-normalized ordered
  plan. Players may revise, reorder, add, remove or replace plan steps, including
  tool arguments and targets. Server-owned identity, revision, lifecycle state and
  validation metadata are immutable.
- First prompt submission auto-starts or resumes a draft. Preview may show
  disposable dice samples, but only `commit_turn` performs authoritative rolls
  and is the sole lock transition.
- Cancel tombstones the draft without confirmation and restart creates a fresh
  revision. Narration plus collapsible action evidence is the single output, and
  post-commit narration corrections change display state only.
- The approval gate is satisfied by REQ-0052's owner decisions recorded here.

## 2. Test Spec

Tests are offline and test-first: backend uses in-memory SQLite and scripted
RNG/tool stubs; frontend uses Vitest plus `npm run build`. Each rejection test
proves no authoritative RNG, tool effect, state write or audit write when
prohibited; disposable preview samples are explicitly labeled and discarded.
The old immediate-turn and duplicate-composer tests are replaced, not retained.

### WP-1

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-1.1 | Approved draft field set and closed-model validation | Every human-approved player-editable field validates with bounds; omitted/server-owned extras and unknown fields are rejected without I/O | `tests/test_turn_draft_contract.py` |
| T-1.2 | Start and resume | `start_turn` creates one active draft with server identity/revision, while an approved resume request returns that same revision instead of a second active draft | `tests/test_turn_draft_service.py` |
| T-1.3 | Draft updates and stale revision | Prompt text and every normalized plan step/argument/target may change, reorder or be added/removed before commit; revision advances, the prior revision receives a deterministic conflict, and no game/tool method runs | `tests/test_turn_draft_service.py` |
| T-1.4 | Guidance/preview | Preview returns copied validation/guidance and disposable samples; it never commits a sample, invokes mutating tools, advances encounters, persists game effects or invokes narration | `tests/test_turn_draft_service.py` |
| T-1.5 | Cancel/restart fallback | The approved UX-equivalent service actions make no committed/economy state change, invalidate the canceled/replaced revision, and leave a reachable fresh-draft path | `tests/test_turn_draft_service.py` |

### WP-2

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-2.1 | Additive migration | Fresh and pre-feature databases acquire nullable draft storage and immutable turn storage at the selected next contiguous PAT-ARCH-008 version, reopen idempotently, and retain prior data | `tests/test_store_migration.py`, `tests/test_turn_store.py` |
| T-2.2 | Draft durability/copies | Save/load/update/cancel survives store reopen and returns fresh JSON; stale revisions do not overwrite newer drafts | `tests/test_turn_store.py` |
| T-2.3 | Atomic whole-turn commit | One `commit_turn` call writes the immutable turn, approved character/encounter/economy result, audit and draft terminal state together, then returns fresh copies | `tests/test_turn_store.py` |
| T-2.4 | Rollback and replay | Serialization, stale revision, invalid state, foreign session, or injected SQLite failure writes nothing; repeating the same commit identity cannot duplicate the turn/effects | `tests/test_turn_store.py`, `tests/test_mutation_store.py` |
| T-2.5 | Immutability | Store APIs expose committed turns read-only; no update method or message-correction adapter changes a committed turn in place | `tests/test_turn_store.py` |

### WP-3

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-3.1 | Whole-plan preparation | Commit-time workflow normalizes/preflights every approved step in order on copied state; no resolver, RNG or writer runs for static failure | `tests/test_turn_commit_workflow.py`, `tests/test_action_economy_service.py` (new) |
| T-3.2 | All-or-nothing turn | RNG/tools and mutation preparation use the whole-turn plan, and one final store call joins all effects/economy/audit with the turn; a later rejection prevents every write and yields no partial-success flag | `tests/test_turn_commit_workflow.py` |
| T-3.3 | Stale/locked commit | A stale revision or disallowed lock transition writes nothing and returns a deterministic conflict, including when another commit completed first | `tests/test_turn_commit_workflow.py` |
| T-3.4 | Narration ordering | Narration starts only after successful `commit_turn`; narration failure cannot make an already committed turn look uncommitted and can be retried as display state | `tests/test_turn_commit_workflow.py` |
| T-3.5 | Legacy delegation | Raw utility behavior still permitted by accepted patterns is preserved, but no legacy service path can commit a structured turn without the draft commit boundary | `tests/test_turn_workflow_service.py`, `tests/test_tool_service.py` |

### WP-4

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-4.1 | One structural API | Exactly one authenticated session turn-operation endpoint accepts a closed discriminated action union and has typed response models; no client-callable per-command turn routes remain | `tests/test_turn_api.py`, `tests/test_openapi.py` |
| T-4.2 | Lifecycle actions | Start/update/preview/cancel/restart/commit map to the draft/workflow services with approved conflict/validation/not-found status contracts and no router-side state logic | `tests/test_turn_api.py` |
| T-4.3 | Wiring and transport | Real `build_services()` exposes the draft service and workflow; docs/OpenAPI agree with the sole endpoint; no WebSocket or raw message path bypasses it for gameplay turns | `tests/test_turn_api.py`, `tests/test_openapi.py`, `tests/test_websocket.py` (new) |

### WP-5

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-5.1 | Single accessible surface | `App` renders one prompt textarea and one narrative output, has no turn-kind/tool/args/target panel, no Game Table/Free Chat tabs, and preserves PAT-ARCH-016 zone identities | `frontend/src/App.turnLifecycle.test.tsx` (new) |
| T-5.2 | Explicit workflow controls | Start, edit, preview, commit, and the approved cancel/restart controls all use the API lifecycle and are reachable by keyboard with named controls and inline errors | `frontend/src/components/Composer.test.tsx`, `frontend/src/lib/api.test.ts` (both new) |
| T-5.3 | Draft and output separation | Reload/resume restores the server draft into the composer, while committed/output data appears only in the output; editing a draft never edits committed text | `frontend/src/App.turnLifecycle.test.tsx` |
| T-5.4 | Commit and fallback behavior | In-flight/locked draft disables duplicate commit, stale/conflict errors retain editable text, and cancel/restart remains usable after preview or commit failure | `frontend/src/App.turnLifecycle.test.tsx` |
| T-5.5 | Approved result rendering | Output renders narration and optional action evidence according to the human-approved raw-result policy; unknown/error responses remain readable and do not clear the draft | `frontend/src/components/NarrativeLog.test.tsx` (new), `frontend/src/App.turnLifecycle.test.tsx` |

## 3. Work Packages

### WP-1: Closed draft contract and lifecycle service

- **Files:** `app/schemas/turn.py`, `app/services/turn_draft_service.py` (new),
  `tests/test_turn_draft_contract.py` (new), `tests/test_turn_draft_service.py` (new).
- **Inputs:** this accepted decision record: prompt plus editable normalized plan;
  `commit_turn` as sole lock; tombstone cancel and immediate restart; existing
  Pydantic v2 `extra="forbid"` models;
  `MAX_INPUT_CHARS`; PAT-ARCH-005 typed-boundary conventions. The prior
  `TurnDeclarationReq` is a behavioral reference only, never an implicit schema.
- **Outputs:** approved closed request/response models for draft identity,
  revision, lifecycle state, editable fields and operation results; one
  `TurnDraftService` that starts/resumes, updates, previews, cancels/restarts and
  authorizes a commit on copied validated data. The preview result contains
  guidance/validation only and accepts injected read-only collaborators.
- **Acceptance criteria:** T-1.1–T-1.5 pass. Extra/server-owned fields are rejected;
  stale identity is deterministic; the service performs no tool, RNG, mutation,
  message, encounter or model inference I/O. Every client-editable field named in
  the decision record is represented; every unspecified field is absent. No route,
  store migration, workflow commit or frontend code is added.
- **Patterns used/created:** proposed PAT-ARCH-022 applied; PAT-ARCH-005 applied.
  No pattern created.

### WP-2: Durable draft and atomic committed-turn storage

- **Files:** `app/services/repos.py`, `app/type_defs.py`,
  `tests/test_store_migration.py`, `tests/test_turn_store.py` (new),
  `tests/test_mutation_store.py`.
- **Inputs:** WP-1's validated draft/committed-turn JSON models; the approved
  cancellation/tombstone policy; the next unallocated `_MIGRATIONS` version;
  existing `commit_mutation` validation/copy behavior and PAT-ARCH-002/008.
- **Outputs:** an additive `sessions.turn_draft` nullable JSON field plus an
  immutable committed-turn storage table; narrow `SessionStore` methods for
  compare-and-revise draft persistence, get/start terminalization, committed-turn
  lookup/list and one `commit_turn` transaction. `commit_turn` accepts prepared
  immutable turn, draft revision/identity, optional validated character/encounter
  changes and bounded audit, then clears or tombstones the draft according to the
  approved policy.
- **Acceptance criteria:** T-2.1–T-2.5 pass. All reads are fresh copies; unknown
  sessions and foreign turn/draft identities fail; commit identity is idempotent;
  any validation/serialization/SQLite failure rolls back draft, turn, state and
  audit. There is no generic JSON replacement or committed-turn update method.
  No service, router or frontend is changed.
- **Patterns used/created:** PAT-ARCH-002/008/018 and proposed PAT-ARCH-022
  applied. No pattern created; all remain at their current status.

### WP-3: Whole-turn preparation and commit orchestration

- **Files:** `app/services/action_economy_service.py`,
  `app/services/turn_workflow_service.py`, `app/services/turn_draft_service.py`,
  `tests/test_turn_commit_workflow.py` (new),
  `tests/test_turn_workflow_service.py`, `tests/test_action_economy_service.py` (new).
- **Inputs:** WP-1's lifecycle models/service and WP-2's `commit_turn` boundary;
  approved rolling/preview and output decisions; existing `TurnWorkflowService`,
  `ActionEconomyService`, tools, typed mutations and `narrate` primitive.
- **Outputs:** a pure/copying whole-plan prepare API in `ActionEconomyService`;
  `TurnWorkflowService` revalidates and locks the live draft revision, prepares all
  server-derived steps/effects, and submits one `commit_turn`. It delegates only
  at commit time, creates no user/assistant message before that point, and calls
  narration only after transaction success. The prior one-step/partial structured
  turn behavior is no longer used for draft commits.
- **Acceptance criteria:** T-3.1–T-3.5 pass. Static/dynamic failure, stale revision
  and re-play cannot partially commit effects/economy/audit. RNG, mutating tools and
  encounter advancement are absent from preview. Successful commit is exactly one
  store transaction; post-commit narration failure is reported as display failure
  without undoing or editing the committed turn.
- **Patterns used/created:** proposed PAT-ARCH-020/021/022 applied; PAT-ARCH-003/
  004/018 applied. No pattern created.

### WP-4: Sole lifecycle API and service wiring

- **Files:** `app/api/v1/turn.py`, `app/api/v1/__init__.py`, `app/deps.py`,
  `app/services/build_services.py`, `app/schemas/turn.py`,
  `tests/test_turn_api.py`, `tests/test_openapi.py`, `tests/test_websocket.py` (new),
  `docs/api/openapi.json`.
- **Inputs:** WP-1's closed action union and WP-3's commit workflow; existing
  local-token route, FastAPI `response_model`, `{"detail": str}` and UtcDatetime
  conventions; existing session opening route.
- **Outputs:** one `POST /api/v1/sessions/{session_id}/turn-workflow` endpoint
  dispatching structural `start_turn`, `update_draft`, `preview_draft`,
  `cancel_turn`, `restart_turn` and `commit_turn` actions. Service wiring exposes
  draft/workflow services. The immediate `POST /turn` route and gameplay bypasses
  through websocket plain-message submission are retired; unrelated message/stream
  behavior remains available only for any explicitly retained compatibility use.
- **Acceptance criteria:** T-4.1–T-4.3 pass. The route contains no state rules or
  raw store calls, 400/404/409/422 behavior follows PAT-ARCH-005, and OpenAPI has
  no old immediate route. A gameplay turn cannot commit by sending an ordinary
  message, WebSocket event or legacy endpoint.
- **Patterns used/created:** PAT-ARCH-001/005 and proposed PAT-ARCH-022 applied.
  No pattern created.

### WP-5: Replace elaborate UX with the single composer/output

- **Files:** `frontend/src/App.tsx`, `frontend/src/components/Composer.tsx`,
  `frontend/src/lib/api.ts`, `frontend/src/index.css`,
  `frontend/src/components/FreeChatTab.tsx` (remove),
  `frontend/src/components/PlayerTurnPanel.tsx` (remove),
  `frontend/src/components/FreeChatTab.test.tsx` (remove),
  `frontend/src/components/PlayerTurnPanel.test.tsx` (remove),
  `frontend/src/App.turnLifecycle.test.tsx` (new),
  `frontend/src/components/Composer.test.tsx` (new),
  `frontend/src/components/NarrativeLog.test.tsx` (new),
  `frontend/src/lib/api.test.ts` (new).
- **Inputs:** WP-4's workflow operation types; human answers for start trigger,
  preview display, cancellation/restart confirmation and raw action-result display;
  existing `App`, `Composer`, `NarrativeLog`, socket/history/event handling and
  PAT-ARCH-016 zone markup.
- **Outputs:** one accessible textarea/composer with labeled lifecycle controls and
  server-draft resume; one `NarrativeLog` output for committed messages/rendered
  narration. Remove the tablist, `FreeChatTab` and `PlayerTurnPanel`. Draft edits,
  preview, cancel/restart and commit use the structural API; ordinary message
  streaming is not repurposed as the turn commit path.
- **Acceptance criteria:** T-5.1–T-5.5 pass and `npm run build` succeeds. The
  prompt and output each occur exactly once; no action-specific form fields are
  present. State survives reload through the server, errors do not discard it,
  and commit/cancel/restart reflect the human-approved policies. Three-zone
  playboard identities, world/entity interactions and unrelated tools remain
  usable.
- **Patterns used/created:** PAT-ARCH-016 and proposed PAT-ARCH-020/022 applied.
  No pattern created.

## 4. Other Details (at most ten lines)
- **Risks:** changing the commit boundary must remove partial-step behavior and avoid dual WebSocket/REST writes; atomicity and sample-disposal tests are the guardrails.
- **Rollback plan:** disable the workflow router/wiring and restore the prior immediate path; additive draft/turn storage remains readable and is not downgraded.
- **Patterns applied/created:** accepted PAT-ARCH-022, proposed PAT-ARCH-020/021 and accepted PAT-ARCH-001/002/003/004/005/008/016/018; no new patterns.
- **Approved lifecycle:** auto-start; prompt/plan edits; read-only preview with disposable samples; tombstone cancel and immediate restart; `commit_turn` sole lock; collapsible evidence; display-only narration correction.
- **Implementation gate:** WP-1 may begin; later packages remain ordered by the work-package dependencies.
- **Output boundary:** narration is display state; action evidence is optional and collapsible; committed mechanics stay immutable.
- **Non-goals:** a new rules engine, LLM intent classifier, arbitrary committed-turn amendment, separate free-chat workspace, production identity, or client-owned draft authority.
