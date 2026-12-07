---
id: SPEC-0042
requirement: REQ-0054
adr: ADR-0036
status: implemented
date: 2026-12-06
---

# Explicit composer chat and turn modes

## 1. Requirement

[REQ-0054](../requirements/LOG.md#req-0054). ADR:
[ADR-0036](../adr/0036-explicit-composer-chat-and-turn-modes.md) (**proposed**).

- Use one explicit client-only composer mode, `chat` or `turn`; each session starts
  in `chat`, and only a successful **Start turn** response enters `turn`.
- `chat` submits the exact nonblank text through the existing WebSocket
  `sendUserMessage` path; `turn` uses only draft/plan autosave, preview, commit,
  cancel, and restart actions.
- Successful commit or cancel exits `turn`; restart and failed terminal actions
  retain it. No draft is started on load or automatically after commit.
- Keep the current slash-picker selection and draft-autosave behavior, including
  trailing spaces; no backend, API, or WebSocket contract changes.

## 2. Test Spec

Run the affected frontend tests from `frontend/` with
`npm test -- src/App.turnLifecycle.test.tsx src/components/Composer.test.tsx`;
finish with `npm run build`. Tests must be added before implementation and must
observe calls and rendered controls rather than internal React state. Keep the
existing lifecycle, slash-picker, and accessibility assertions passing.

### WP-1

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-1.1 | Initial normal mode and session load | The composer renders **Send** and **Start turn**, renders no turn-only controls or plan editor, and `startTurnDraft` is not called | `frontend/src/App.turnLifecycle.test.tsx` |
| T-1.2 | Plain chat and slash submission | In normal mode, submitting a plain message and a slash command calls the existing socket `sendUserMessage` once per submission with the exact text, a client-message id, and the current `narrativeOnly` value | `frontend/src/App.turnLifecycle.test.tsx` |
| T-1.3 | Explicit Start turn transition | Starting with text in the composer calls `startTurnDraft` for the current session with that text and the current plan; success removes normal controls and exposes the active-turn controls | `frontend/src/App.turnLifecycle.test.tsx` |
| T-1.4 | Active-mode dispatch isolation | While active, form Enter cannot call the normal socket path or commit implicitly, and the slash picker is not requested or rendered; ordinary prompt and plan edits remain editable and autosaved | `frontend/src/App.turnLifecycle.test.tsx`, `frontend/src/components/Composer.test.tsx` |
| T-1.5 | Active trailing-space autosave | An active draft edit ending in whitespace is passed unchanged to `updateTurnDraft`, including when produced by slash-picker-compatible text such as `"/roll "` | `frontend/src/App.turnLifecycle.test.tsx` |
| T-1.6 | Commit exit | A successful commit, including a committed display-failure response, executes one `commitTurnDraft`, clears active draft state, does not call `startTurnDraft` again, and restores normal controls; a subsequent Send uses the socket | `frontend/src/App.turnLifecycle.test.tsx` |
| T-1.7 | Cancel exit and restart retention | Successful cancel restores normal controls without committing; successful restart keeps turn-only controls. Failed commit/cancel operations keep active mode and editable text | `frontend/src/App.turnLifecycle.test.tsx` |
| T-1.8 | Composer control matrix | `chat` renders Send/Start turn but not plan/turn-only controls; `turn` renders plan/Preview/Commit/Cancel/Restart but not Send/Start turn; controls retain their disabled and error behavior | `frontend/src/components/Composer.test.tsx` |
| T-1.9 | Normal slash picker regression | In `chat`, slash selection by Space remains non-submitting, preserves the selected command plus trailing space, leaves the caret at the end, and permits later normal submission; this does not occur in `turn` | `frontend/src/components/Composer.test.tsx` |

## 3. Work Packages

### WP-1: Restore explicit chat mode and gate turn-planning actions

- **Files:** `frontend/src/App.tsx`, `frontend/src/components/Composer.tsx`,
  `frontend/src/App.turnLifecycle.test.tsx`,
  `frontend/src/components/Composer.test.tsx`.
- **Inputs:** `App` already owns the session WebSocket, draft/plan state, and the
  structural `startTurnDraft`, `updateTurnDraft`, `previewTurnDraft`,
  `commitTurnDraft`, `cancelTurnDraft`, and `restartTurnDraft` helpers.
  `SessionSocket.sendUserMessage(text, clientMessageId, narrativeOnly)` is the
  normal chat/slash path. `Composer` already owns slash selection and
  `PlanEditor`. PAT-ARCH-022 remains accepted for server-owned revisioned drafts,
  but its auto-start wording is under the proposed ADR-0036 amendment and must
  not be edited or treated as accepted here. Treat the scoped files' current
  slash-selection and autosave behavior as the baseline; amend it without
  replacing or broadening that work.
- **Outputs:**
  1. In `App.tsx`, add explicit client state with the literal union
     `chat | turn`, defaulting to `chat`. Reset it to `chat` and clear
     session-specific active-draft references when the session changes. Remove
     session-load draft creation and every automatic post-commit start.
  2. Add a normal-submit handler that runs only in `chat`: require a connected
     socket, a usable session, and nonblank text; pass the exact current draft,
     a fresh client-message id, and `narrativeOnly` to `sendUserMessage`; mark
     the chat send as in flight and clear the composer only after that call
     succeeds. It must never call a turn lifecycle helper.
  3. Entering `turn` happens only after `startTurnDraft(sessionId,
     desiredPrompt, desiredPlan)` succeeds. Keep existing serialized
     revision-bearing autosave and pass prompt text without trimming. On a
     successful commit or cancel, clear the active reference, preview/save
     error state, draft and plan, then set mode to `chat`; still refresh
     committed messages after commit. On restart success, remain `turn`.
     Failure leaves the prior mode and text intact. A committed
     `display_failed` response still counts as a successful commit exit.
  4. In `Composer.tsx`, expose the explicit mode as a required prop. In `chat`,
     render slash-picker behavior plus named **Send** and **Start turn**
     controls; do not render `PlanEditor` or preview/commit/cancel/restart/save
     controls. In `turn`, render prompt/plan editing plus
     Preview/Commit/Cancel/Restart and save status/error controls, but no Send,
     Start turn, slash picker, or slash-tool fetch. The form submit and Enter
     paths in `turn` are no-ops for dispatch; only the explicit Commit action
     invokes `onCommit`.
  5. Wire `App` to the mode-specific callbacks: normal form submission goes to
     the WebSocket handler, while turn actions retain their existing structural
     API handlers. Disable duplicate sends/actions and retain the existing
     error, stale-save retry, keyboard, focus, and disabled-control behavior.
  6. Extend the two named test files to cover T-1.1–T-1.9 using stable mocked
     socket functions and explicit mode transitions. Preserve the existing
     Space-selection test: selecting a slash tool is an edit, not a send, and
     the resulting trailing space remains present.
- **Acceptance criteria:** T-1.1–T-1.9 pass and `npm run build` succeeds from
  `frontend/`. Normal plain text and slash commands use only WebSocket
  `sendUserMessage`; active-turn Enter/form submission uses neither that method
  nor any implicit commit path. Start is the sole draft-entry control, commit
  and cancel are the only terminal exits, restart remains active, and no
  session-load or post-commit auto-start occurs. Autosave preserves exact draft
  text, including trailing spaces. Existing uncommitted slash-picker behavior,
  message output, three-zone playboard semantics, and unrelated controls remain
  unchanged. No file outside the explicit list is modified.
- **Patterns used/created:** accepted PAT-ARCH-016 and accepted PAT-ARCH-022
  applied; ADR-0036 proposes only a lifecycle amendment to PAT-ARCH-022. No
  pattern created and no pattern status changed.

## 4. Other Details (at most ten lines)
- **Risks:** stale client mode or callback wiring could let a form submit cross
  the chat/turn boundary; tests assert both rendered controls and transport calls.
- **Rollback plan:** revert this four-file frontend change; server draft state and
  all existing API/WebSocket contracts remain compatible.
- **Patterns applied/created:** PAT-ARCH-016 applied; PAT-ARCH-022 applied with
  ADR-0036's proposed amendment pending acceptance; none created.
- **Non-goals:** backend dispatch policy, new REST/WS endpoints, transport
  validation, draft schema changes, slash-autosave expansion, and a second
  composer or duplicate chat workspace.
