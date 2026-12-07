---
id: SPEC-0043
requirement: REQ-0055
adr: ADR-0037
status: draft
date: 2026-12-06
---

# Shared Admin and Story Transcript Views

## 1. Requirement

[REQ-0055](../requirements/LOG.md#req-0055). ADR:
[ADR-0037](../adr/0037-shared-admin-story-transcript.md) (proposed).

- One `SessionStore` message history is authoritative; Admin and Story are
  client projections over it, not separately persisted conversations.
- Plain chat, interview text, mechanics, lookups, receipts and failures are
  admin; openings, locked intent and explicit narration are narrative.
- Draft start, interview and preview are read-only. One revision-checked commit
  atomically resolves mechanics and writes the durable receipt, without model
  narration.
- Explicit `/narrate last-turn` converts only the latest committed result plus
  bounded canon story context into display narration and cannot mutate mechanics.
- Follow accepted PAT-ARCH-001, 005, 013 and 022; ADR-0037's refinements to
  proposed PAT-ARCH-020/021/023 remain proposed and must not be marked accepted.

## 2. Test Spec

Backend tests use the in-memory store and model/tool fakes; frontend tests use
Vitest and `npm run build`. Add each package's tests before its production
change. Rejections must prove the prohibited store, RNG, tool or inference call
did not occur.

### WP-1

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-1.1 | Classify plain chat, `/roll`, `/attack`, lookups and `/narrate` | Plain chat and every mechanical/tool command except explicit `/narrate` are `admin`; `/narrate` is `narrative` | `tests/test_narrative_admin_messages.py` |
| T-1.2 | Shared REST/WS submission | Both transports store the server-computed kind; client-supplied `meta.kind` cannot override it, and command/reply use the approved classification | `tests/test_session_messages.py`, `tests/test_websocket.py` |
| T-1.3 | Opening and final-intent declarations | Opening creation remains narrative; a locked turn intent is narrative while interview and mechanical evidence remain admin | `tests/test_opening_narration.py`, `tests/test_turn_commit_workflow.py` |
| T-1.4 | Pattern boundary | `PAT-ARCH-013` remains server-owned metadata; frontend code contains no slash-text classifier and still reads `meta.kind` | `tests/test_patterns.py`, `frontend/src/components/NarrativeLog.test.tsx` |

### WP-2

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-2.1 | Start a D&D turn from normal chat | One active revisioned draft is created and an ordered admin interview entry is persisted; character, encounter, economy, audit, RNG and mutator calls are zero | `tests/test_turn_interview.py` |
| T-2.2 | Interview update/preview | Player questions/clarifications and deterministic DM guidance are admin rows; returned validation/samples are copied and labeled non-authoritative, with no state mutation | `tests/test_turn_interview.py` |
| T-2.3 | Invalid or stale interview | Validation/conflict is persisted as an admin recoverable error and the active draft/revision remains usable when appropriate; no mechanics run | `tests/test_turn_interview.py`, `tests/test_turn_api.py` |
| T-2.4 | Tab-independent active draft | API reload/resume returns the existing server-owned draft and interview history, so the unfinished turn is not client-tab state | `tests/test_turn_draft_service.py`, `tests/test_turn_api.py` |

### WP-3

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-3.1 | Successful whole-turn commit | State/economy/audit, immutable committed turn, draft terminalization, one narrative final-intent row and one admin receipt row succeed in one transaction | `tests/test_turn_store.py`, `tests/test_turn_commit_workflow.py` |
| T-3.2 | Receipt durability and replay | Reopen returns fresh copies and exactly one receipt/final-intent pair; replay with the same identity creates no duplicate rows or effects | `tests/test_turn_store.py` |
| T-3.3 | Transaction rollback | Injected receipt insert, serialization or SQLite failure rolls back all mechanics, committed turn, draft terminalization and message rows | `tests/test_turn_store.py`, `tests/test_mutation_store.py` |
| T-3.4 | Non-narrating commit | Commit never calls narrator, adjudicator, `/narrate`, inference or display persistence; response has committed evidence/receipt and `narration: null` | `tests/test_turn_commit_workflow.py`, `tests/test_turn_api.py` |
| T-3.5 | Receipt classification | Receipt is admin with stable committed-turn identity/evidence metadata; final intent is narrative and neither row is absent from one shared list | `tests/test_turn_commit_workflow.py`, `tests/test_message_snapshot.py` |

### WP-4

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-4.1 | `/narrate last-turn` resolution | Exactly the latest committed turn for the session is selected; no draft, admin-chat text or mechanics tool is mined into its source | `tests/test_narrate_last_turn.py` |
| T-4.2 | Bounded context | Prompt assembly uses committed turn evidence plus only bounded, completed, canon narrative messages; admin rows never enter the narrator prompt or recap | `tests/test_narrate_last_turn.py`, `tests/test_prompt_builders.py` |
| T-4.3 | Successful explicit narration | One narrative assistant reply is persisted after commit, linked to the committed identity; character, encounter, economy, audit and draft remain byte-for-byte unchanged | `tests/test_narrate_last_turn.py` |
| T-4.4 | Narration failure | Failure is recorded as an admin recoverable error, the mechanical receipt remains committed, and retry performs no mechanics or duplicate commit | `tests/test_narrate_last_turn.py` |
| T-4.5 | No committed turn | A typed 4xx/tool error says no committed turn is available; no model call or message is created | `tests/test_narrate_last_turn.py`, `tests/test_tool_service.py` |

### WP-5

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-5.1 | Shared-view controls | Admin Chat and Story/Narrative Chat tabs render from the same `messages` prop and ordered history, with accessible selected state | `frontend/src/components/NarrativeLog.test.tsx` |
| T-5.2 | Projection boundaries | Story renders only narrative rows; Admin renders OOC, interview, tool/lookup, receipt and recovery rows, and switching tabs does not fetch or write another history | `frontend/src/components/NarrativeLog.test.tsx`, `frontend/src/lib/kind.test.ts` |
| T-5.3 | Draft preservation | Switching views retains composer text, active plan, preview/error and server draft reference; the composer is not remounted or reset | `frontend/src/App.turnLifecycle.test.tsx` |
| T-5.4 | Commit UX | Commit leaves turn mode, shows the admin receipt without auto-invoking narration, and exposes the existing explicit `/narrate last-turn` submission path | `frontend/src/App.turnLifecycle.test.tsx` |

## 3. Work Packages

### WP-1: Make transcript kinds authoritative and exclusive

- **Files:** `app/intelligence/tool_handler.py`, `app/services/messages.py`,
  `app/services/inference_service.py`, `app/api/v1/turn.py`,
  `tests/test_narrative_admin_messages.py`, `tests/test_session_messages.py`,
  `tests/test_websocket.py`, `tests/test_opening_narration.py`,
  `tests/test_turn_commit_workflow.py`, `tests/test_patterns.py`,
  `frontend/src/components/NarrativeLog.test.tsx`.
- **Inputs:** PAT-ARCH-001 provides one store; PAT-ARCH-005 owns route contracts;
  PAT-ARCH-013 reserves server-owned `meta.kind`. Current REST/WS user
  submission converges on `submit_user_message`.
- **Outputs:** Set `NARRATIVE_TOOLS` to explicit narrative creation only
  (`narrate`); classify normal chat, roll/attack and all lookup/mechanical tools
  as admin. Preserve the opening's explicit narrative kind. Ensure a final
  committed intent may be explicitly marked narrative by the commit boundary,
  while interview/mechanical evidence is admin. Keep classification in the
  backend and add a regression check that frontend code never parses slash text
  to determine kind.
- **Acceptance criteria:** T-1.1–T-1.4 pass. One submitted payload receives the
  same `meta.kind` through REST and WS, and unknown/client-supplied kind data is
  ignored rather than trusted. No new transport or store is introduced; existing
  opening and explicit narration remain narrative.
- **Patterns used/created:** accepted PAT-ARCH-001, 005, 013 applied; no pattern
  created and no pattern status changed.

### WP-2: Record the guided turn interview in Admin

- **Files:** `app/services/turn_draft_service.py`,
  `app/services/turn_workflow_service.py`, `app/api/v1/turn.py`,
  `app/schemas/turn.py`, `tests/test_turn_interview.py`,
  `tests/test_turn_draft_service.py`, `tests/test_turn_api.py`.
- **Inputs:** The current turn workflow already exposes
  `start_turn/update_draft/preview_draft/cancel/restart/commit_turn` and the
  store already owns a revisioned draft. The shared message store accepts
  completed server-owned rows.
- **Outputs:** On explicit Start turn, persist the player's current declaration
  request and one bounded DM interview/guidance response as admin transcript
  rows linked by draft identity. Treat preview as an Admin interview exchange:
  the player's locked request text is represented once, deterministic guidance
  and disposable sample labels are represented as assistant rows, and no
  keystroke-level autosave creates duplicate transcript entries. Return
  recoverable stale/validation errors in Admin while preserving the active
  draft when the server says it is still usable. Do not invoke PAT-ARCH-018/021
  mutation, RNG-authoritative resolution, narrator or inference during this
  package's start/update/preview paths.
- **Acceptance criteria:** T-2.1–T-2.4 pass and start/update/preview/cancel/
  restart remain revision checked. The transcript has an ordered interview even
  after page reload, but `turn_draft` remains the sole editable draft authority;
  normal admin interview content is never marked narrative or committed state.
  The existing PAT-ARCH-022 API shape remains the route contract.
- **Patterns used/created:** accepted PAT-ARCH-022; proposed PAT-ARCH-020/021
  only as ADR-0037-refined ownership boundaries. No new pattern.

### WP-3: Atomically commit mechanics, final intent and mechanical receipt

- **Files:** `app/services/repos.py`, `app/type_defs.py`,
  `app/services/turn_workflow_service.py`, `app/schemas/turn.py`,
  `app/api/v1/turn.py`, `tests/test_turn_store.py`,
  `tests/test_turn_commit_workflow.py`, `tests/test_mutation_store.py`,
  `tests/test_message_snapshot.py`, `docs/api/openapi.json`.
- **Inputs:** `SqliteSessionStore.commit_turn` is the existing atomic boundary
  for draft, state/economy, committed turn and audit. `TurnWorkflowService`
  prepares all mechanics before that call. Message inserts can occur inside the
  same lock and SQL transaction without a second session store.
- **Outputs:** Extend the commit call with bounded, server-built final-intent and
  receipt records. In one transaction insert the immutable committed turn,
  coupled effects/audit, terminal draft, a narrative user final-intent message
  and an admin assistant receipt with committed identity and action evidence.
  Remove automatic declaration-narration orchestration and all narrator,
  adjudicator, display-store writes and retry-on-display behavior from commit.
  Return committed evidence, receipt identity and `narration: null`; preserve
  idempotent replay by deriving the same rows from the commit identity.
- **Acceptance criteria:** T-3.1–T-3.5 pass. Any failure before transaction end
  leaves the draft active and all authoritative/display rows unchanged. A
  successful commit always has one durable `committed_turns` record and one
  receipt, and performs no model call. Final intent contains only the locked
  player declaration (not tool prose); mechanics are represented by the receipt,
  not mined as story.
- **Patterns used/created:** accepted PAT-ARCH-001, 005, 008, 018 and 022;
  proposed PAT-ARCH-020/021 under ADR-0037's refinement. No new pattern.

### WP-4: Add explicit, bounded last-turn narration

- **Files:** `app/intelligence/tools/narrate.py`,
  `app/intelligence/adjudication.py`, `app/intelligence/prompt_builders.py`,
  `app/services/inference_service.py`, `tests/test_narrate_last_turn.py`,
  `tests/test_prompt_builders.py`, `tests/test_tool_service.py`.
- **Inputs:** `SessionStore` exposes `list_committed_turns` and the shared message
  list; `/narrate` is dispatched through the public inference/tool services.
  A successful committed turn is read-only evidence and an explicit narrative
  request is the only trigger for this package.
- **Outputs:** Recognize the exact `last-turn` argument (case-insensitively),
  resolve the newest committed turn and reject when none exists. Assemble
  narrator/adjudicator input from copied committed mechanics plus the bounded
  canonical narrative projection only; exclude admin rows, OOC text, receipts,
  interview/errors and raw tool commands. Persist only narrative display output.
  Record failed explicit narration as an admin retry event, without changing or
  recommitting the turn. Keep ordinary `/narrate <text>` behavior available for
  explicit, non-last-turn narration.
- **Acceptance criteria:** T-4.1–T-4.5 pass. Last-turn narration performs zero
  RNG, mutation, economy or commit-store calls and writes no authoritative
  receipt. Normal admin chat cannot appear in its input, and world/story
  processing sees only completed canon narrative rows. Invalid fallback/model
  output follows PAT-ARCH-023 without promoting proposed consequences to state.
- **Patterns used/created:** accepted PAT-ARCH-003 and 015; proposed
  PAT-ARCH-023 only as refined by ADR-0037. No new pattern or status change.

### WP-5: Render Admin and Story as projections of one mounted transcript

- **Files:** `frontend/src/App.tsx`,
  `frontend/src/components/NarrativeLog.tsx`, `frontend/src/lib/kind.ts`,
  `frontend/src/App.turnLifecycle.test.tsx`,
  `frontend/src/components/NarrativeLog.test.tsx`,
  `frontend/src/lib/kind.test.ts`, `frontend/src/styles/playboard.css`,
  `frontend/src/styles/components/roll-cards.css`.
- **Inputs:** `App` already owns one ordered `messages` array, one socket and
  one revisioned composer/draft. Each row carries server-owned `meta.kind`.
  Existing Game Table, correction, marks, scrolling and accessibility behavior
  must remain available in each view.
- **Outputs:** Replace the binary narrative-only presentation with accessible
  Admin Chat and Story/Narrative Chat tabs inside the stable Game Table. Pass the
  same array to one projection component: Story filters to `kind !== admin`
  (legacy missing kind remains narrative); Admin renders admin rows and no
  narrative rows. Keep composer, draft, active plan, preview and errors mounted
  above or below the view switch so tab changes are pure presentation. Remove
  commit narration cards and retry-display controls; commit shows the committed
  receipt on Admin and leaves explicit `/narrate last-turn` as a normal composer
  command.
- **Acceptance criteria:** T-5.1–T-5.4 pass and `npm run build` succeeds from
  `frontend/`. Switching never calls `listMessages`, creates a session/socket or
  resets draft state. Story never displays OOC/tool/interview/receipt/error rows;
  Admin shows them and preserves existing correction/mark controls where valid.
  No slash-text classification is added client-side and no second chat history,
  socket or composer is created.
- **Patterns used/created:** accepted PAT-ARCH-001, 013, 014, 016 and 022
  applied; no pattern created.

## 4. Other Details (at most ten lines)
- **Risks:** old mixed-history callers and tests may assume roll/attack are
  narrative or commit auto-narrates; update those assertions at the named boundaries.
- **Risks:** a receipt insert outside the commit transaction would expose
  committed mechanics without durable Admin evidence; the store transaction test is mandatory.
- **Rollback plan:** revert transcript/view filtering, then restore legacy
  `NARRATIVE_TOOLS` and post-commit display; the shared schema remains compatible.
- **Patterns applied/created:** PAT-ARCH-001/003/005/008/013/014/015/016/018/022
  applied; PAT-ARCH-020/021/023 remain proposed and ADR-0037-refined; none created.
- **Non-goals:** new session history, server-filtered projection endpoints,
  multi-tenant privacy, arbitrary interview AI, new mechanics/rulesets, or
  automatic narration at commit.
