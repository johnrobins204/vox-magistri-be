---
id: SPEC-0034
requirement: REQ-0045
adr: null
status: draft
date: 2026-12-05
---

# Manual narration pinning through the world-entity pipeline (spec-lite)

## 1. Requirement

[REQ-0045](../requirements/LOG.md#req-0045). ADR: none.

- Use only `POST /api/v1/world/entities`; create `status: "pending"` with
  selected text as `name`, `kind: "other"`, the current `session_id`, and no
  client-supplied evidence.
- Preserve native text selection, including a double-clicked word, and make the
  action available from narration bubbles without changing stored message text.
- Provisional defaults: no pre-submit confirmation or edit step; action button
  appears under the source bubble; truncate names over 120 characters; derive
  notes as a centered window bounded to 1,000 characters, omitting no evidence.
- A created pending row enters the existing World Builder Discoveries state and
  remains subject to its existing approve/reject/edit flow.
- All provisional UX defaults above involving confirmation, placement, or
  clipping/context bounds require explicit human confirmation before becoming
  settled product behavior.

## 2. Test Spec

Write tests before the corresponding production changes. Vitest exercises the
pure request builder with mocked API transport; Python frontend contract tests
exercise wiring not otherwise covered by a component-test environment. Run
focused Vitest tests, `pytest -q tests/test_manual_world_pin_frontend.py`, and
`npm run build`; browser checks are called out where native selection matters.

### WP-1: Pending-pin request preparation

| ID | Exercise | Expected observable outcome | Target file |
|---|---|---|---|
| T-1.1 | Ordinary selected phrase in narration | Draft has trimmed selection as `name`, `kind: "other"`, `status: "pending"`, current session, and narration-derived notes | `frontend/src/lib/manualWorldPin.test.ts` |
| T-1.2 | Whitespace, non-selection, and 120-character boundary | Empty selections yield no draft; outer whitespace is removed; names longer than 120 characters are truncated while the full selection remains in notes when the 1,000-character notes limit permits | `frontend/src/lib/manualWorldPin.test.ts` |
| T-1.3 | Long narration around a selection | Notes contain one contiguous bounded excerpt including the selection, never exceed 1,000 characters, and no `evidence` field is emitted | `frontend/src/lib/manualWorldPin.test.ts` |
| T-1.4 | Submit a valid prepared draft | One call reaches `createWorldEntity` with the exact pending payload and the returned `WorldEntity` is propagated | `frontend/src/lib/manualWorldPin.test.ts` |

### WP-2: Native narration selection and action

| ID | Exercise | Expected observable outcome | Target file |
|---|---|---|---|
| T-2.1 | Double-click and drag-select text in a rendered narration bubble | Native selection remains intact and “Pin to world assets” appears for the source message, including selections crossing existing entity-mark spans | `tests/test_manual_world_pin_frontend.py` (plus manual browser check) |
| T-2.2 | Selection outside a bubble, an empty selection, an editing textarea, or an admin/roll/command card | No manual-pin action is exposed and stored/corrected message content is unchanged | `tests/test_manual_world_pin_frontend.py` (plus manual browser check) |
| T-2.3 | Provisional over-limit behavior and keyboard/accessibility check | The action is disabled or reports the 120-character error without a POST; it is a labeled button usable by keyboard and status/error output is announced | `tests/test_manual_world_pin_frontend.py` (plus manual browser check) |
| T-2.4 | Frontend regression gate | The focused contract tests and production TypeScript/Vite build pass | `tests/test_manual_world_pin_frontend.py` |

### WP-3: Existing world persistence and approval integration

| ID | Exercise | Expected observable outcome | Target file |
|---|---|---|---|
| T-3.1 | Successful manual pin | App calls the existing world create operation once, prepends the returned pending entity to client state, and leaves the World Builder pipeline available | `tests/test_manual_world_pin_frontend.py` |
| T-3.2 | Failed manual pin | Existing API error text is shown near the action, no optimistic entity remains, and the user can retry | `tests/test_manual_world_pin_frontend.py` (plus manual browser check) |
| T-3.3 | Open World Builder after pinning | The new row is shown under Discoveries and can be approved/rejected/edited by its current controls, with no alternate storage or approval component | `tests/test_manual_world_pin_frontend.py` (plus manual browser check) |
| T-3.4 | Network contract regression | No route other than `POST /api/v1/world/entities` is added for manual pinning; no backend file or evidence payload is introduced | `tests/test_manual_world_pin_frontend.py` |

## 3. Work Packages

### WP-1: Add the testable manual-pin request builder

- **Files:** `frontend/package.json`, `frontend/package-lock.json`,
  `frontend/src/lib/manualWorldPin.ts` (new),
  `frontend/src/lib/manualWorldPin.test.ts` (new).
- **Inputs:** `frontend/src/lib/api.ts` already exports
  `createWorldEntity(WorldEntityCreatePayload)`, whose supported fields are
  `name`, `kind`, `aliases`, `notes`, `status`, and `session_id`; the backend
  accepts 120-character names and 1,000-character notes and rejects client
  evidence. `vitest` is not currently configured. Treat `message.content` and
  selected text as plain strings.
- **Outputs:** Add a minimal Vitest test script/config as needed and implement a
  pure draft builder plus one submit function. The builder trims outside
  selection whitespace, truncates the entity name at 120 characters, and
  computes one contiguous notes window including the full selection. Center
  that window as needed and cap it at 1,000 characters; if the selection itself
  exceeds that cap, preserve the notes-prefix of the selection. The submit
  function calls only
  `createWorldEntity` with `other`, empty aliases, `pending`, the supplied
  session id, prepared notes, and no evidence, and returns that existing API's
  result.
- **Acceptance criteria:** T-1.1 through T-1.4 MUST pass. Selection identity and
  narration remain   unchanged; no DOM, React state, persistence, HTTP route, or parallel
  approval API is added in this package. Boundary trimming may reduce outer
  whitespace but MUST NOT rewrite internal text. Names are at most 120
  characters. Notes length is always within 1,000 characters and preserves the
  complete selection when it fits within that limit.
- **Patterns used/created:** accepted
  [PAT-ARCH-014](../patterns/architecture/PAT-ARCH-014-client-derived-display-marks.md)
  for pure client-side text derivation; none created.

### WP-2: Expose selection in narrative bubbles

- **Files:** `frontend/src/components/NarrativeLog.tsx`,
  `frontend/src/index.css`, `tests/test_manual_world_pin_frontend.py` (new).
- **Inputs:** `manualWorldPin.ts` accepts raw narration and selection and reports
  either a valid prepared draft or a 120-character validation error. `Bubble`
  renders assistant and player narrative in a paragraph whose
  `segmentText(...).map(...)` output may contain `.entity-mark` spans; admin,
  roll, and command rows use separate renderers. This package receives an
  optional callback prop for submitting a prepared draft and optional submission
  state/error from its parent, so the current App call remains buildable before
  WP-3 supplies the real values.
- **Outputs:** Capture browser selection only when its range is wholly inside the
  current rendered narration paragraph, including on double-click or drag; keep
  native selection and do not intercept its text or add markup. Provisionally
  render one “Pin to world assets” button in the source bubble’s action area
  with visible in-progress, success, or error state and an accessible label;
  clear stale selection state when selection is empty or moves elsewhere.
  Disable submission for an invalid 120-plus draft and style without making
  paragraph text unselectable. Add source-contract tests for scope, action
  wiring, accessibility, and no forbidden backend/approval additions.
- **Acceptance criteria:** T-2.1 through T-2.4 MUST pass. Selection works across
  text nodes and entity-mark spans; no action is added to edit textareas,
  `AdminCard`, `RollCard`, or command echoes. The package MUST NOT mutate
  `message.content`, invoke an API directly, open a separate approval UI, or
  replace native selection. Material provisional UX placement and interaction
  remain flagged for human confirmation.
- **Patterns used/created:** PAT-ARCH-014 (accepted); none created.

### WP-3: Wire pins into App state and World Builder approval

- **Files:** `frontend/src/App.tsx`,
  `frontend/src/components/NarrativeLog.tsx`,
  `tests/test_manual_world_pin_frontend.py`.
- **Inputs:** `NarrativeLog` supplies a valid prepared selection draft and a
  submission callback contract from WP-2. `manualWorldPin.ts` supplies the
  single submit operation from WP-1. `App` owns `sessionId`, `entities`, and
  `setErrorText`; `WorldBuilderModal` already discovers pending rows from the
  shared `entities` state and provides its existing approval/rejection/edit
  controls.
- **Outputs:** Add one App handler that rejects submission without a session,
  calls the WP-1 operation once, prepends the returned pending entity to shared
  state, and reports progress/success/failure to the originating NarrativeLog
  action. Pass that state and handler through `NarrativeLog`. On failure preserve
  state and permit retry. Provisionally do not auto-open World Builder and do
  not prompt; the created row is available when the existing modal is opened.
- **Acceptance criteria:** T-3.1 through T-3.4 MUST pass. Every success is a real
  create through the existing endpoint with no optimistic success before its
  response; duplicate response or state wiring MUST use the returned entity
  unchanged. Approval continues solely in World Builder, no schema/store/meta
  changes occur, and no second route, persistence model, detector, evidence
  payload, or approval state machine is introduced. Any global error text MUST
  not suppress the local retryable action status.
- **Patterns used/created:** accepted
  [PAT-ARCH-005](../patterns/architecture/PAT-ARCH-005-http-api-contract.md) and
  [PAT-ARCH-014](../patterns/architecture/PAT-ARCH-014-client-derived-display-marks.md);
  none created.

## 4. Other Details (at most ten lines)

- **Risks:** selection ranges vary across browsers and context capping may omit
  useful evidence; executable helper tests plus a native-selection checklist
  cover the specified defaults.
- **Rollback:** revert the frontend packages and test dependency only; no
  migration or stored-data rollback is required.
- **Patterns applied/created:** PAT-ARCH-005 and PAT-ARCH-014 (accepted);
  none created or changed.
- **Open—human confirmation:** confirm immediate versus confirm/edit before
  POST, and whether the selected phrase should become editable first.
- **Open—human confirmation:** confirm action placement (bubble footer default
  or a contextual floating control) after click/double-click.
- **Open—human confirmation:** confirm over-120 handling (disable/error versus
  trim) and whether notes should center around selection, use fixed sides, or
  reuse a detector-style 160-character evidence bound plus surrounding notes.
- **Open—human confirmation:** confirm whether the 1,000-character notes window
  may be word-trimmed and whether a successful pin auto-opens World Builder.
- **Non-goals:** backend/API/schema work, client evidence, automatic miss
  detection, re-mining history, duplicate prevention, or a new approval UI.
