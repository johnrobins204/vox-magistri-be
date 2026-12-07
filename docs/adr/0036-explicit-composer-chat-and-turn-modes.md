---
id: ADR-0036
status: proposed
date: 2026-12-06
requirement: REQ-0054
supersedes: null
superseded_by: null
---

# Explicit Composer Chat and Turn Modes

## Context

[REQ-0054](../requirements/LOG.md#req-0054) repairs a UI boundary introduced
by ADR-0034. `App.tsx` currently auto-starts a draft on session load, maps the
form submit to `submitDraft`, and starts another draft after commit. `Composer`
has no normal Send action or active-mode distinction, although `ws.ts` already
provides `sendUserMessage`. This amends only the ADR-0034 start trigger and mode
controls; PAT-ARCH-020/021 commit ownership and PAT-ARCH-022 server authority,
revisioning and atomic commit remain in force.

Trigger: this deviates from accepted PAT-ARCH-022's first-submission auto-start
rule and has more than one viable dispatch design. No dependency or persistence
change is proposed.

## Decision Drivers

Scores are 1-5; weighted total is `sum(weight × score / 5)`.

| Dimension | Weight | Why it matters here |
|---|---:|---|
| Simplicity / smallest edit | 18 | The repair is local to a hobby-project composer; `App.tsx` already owns both paths. |
| Reversibility | 10 | A proposed UI state boundary should not redesign the workflow API. |
| Maintainability for one part-time person | 12 | Mode behavior must be visible in one App/Composer boundary. |
| Reuse of existing patterns/dependencies | 8 | Reuse the existing WebSocket sender and structural turn endpoint. |
| Fun / learning value | 3 | A bounded UI state transition is useful without adding infrastructure. |
| Performance / scalability | 1 | Both paths are already local React state plus existing I/O. |
| Security hardening | 1 | Existing authenticated transports and validation are unchanged. |
| Composer dispatch isolation | 27 | Ordinary sends and turn-planning saves must be mutually exclusive. |
| Draft/normal-mode integrity | 20 | Commit/cancel transitions and slash-autosave edits must not be lost. |

## Considered Options

1. **Explicit client mode state around the existing transports.** Idle composer
   sends through `sendUserMessage`; Start enters an active draft; active controls
   call only the draft workflow; terminal actions return to idle.
2. **Client mode plus a backend active-draft dispatch gate.** Add active-draft
   checks to REST/WS message submission as a second line of defense.
3. **Status quo.** Keep session-load auto-start, form-submit commit and automatic
   post-commit restart.

## Rubric Scoring

| Dimension | Option 1 | Option 2 | Option 3 |
|---|---|---|---|
| Simplicity 18 | 5 — removes two `App.tsx` auto-starts and renders two control sets | 2 — also changes `messages.py`, REST/WS paths and error contracts | 5 — no code change |
| Reversibility 10 | 5 — one UI state flag plus existing APIs | 3 — couples ordinary transports to draft persistence | 5 — no new coupling |
| Maintainability 12 | 4 — mode choice is visible at the App/Composer boundary | 3 — enforcement is duplicated in client and two transports | 2 — current `submitDraft` ambiguity remains in `App.tsx` |
| Reuse 8 | 5 — uses `ws.sendUserMessage` and current `turn-workflow` | 3 — duplicates a lifecycle rule already expressed by the composer | 3 — uses turn API only and leaves the existing socket sender unused |
| Fun 3 | 3 — small explicit state-machine repair | 4 — adds transport semantics and failure cases | 1 — no design work |
| Performance 1 | 5 — no added request or store read | 3 — every ordinary submit would inspect draft state | 5 — current I/O only |
| Security 1 | 4 — authenticated send/commit boundaries are unchanged | 5 — server also rejects accidental normal dispatch | 4 — existing validation remains, but mode intent is wrong |
| Dispatch isolation 27 | 5 — Composer selects one submit path and active mode hides Send/picker | 5 — also blocks direct REST/WS clients | 1 — `App.tsx` form submit always commits a turn |
| Draft/normal integrity 20 | 5 — keeps server autosave and clears mode only on terminal actions | 5 — keeps same lifecycle plus backend protection | 1 — commit immediately creates a new active draft |

| Option | Weighted total |
|---|---:|
| 1 | **96.2** |
| 2 | 76.2 |
| 3 | 49.4 |

## Decision Outcome

Choose option 1. `App.tsx` must start in normal-chat mode, dispatch normal
plain/slash text through the existing WebSocket method, and create or resume a
draft only on Start turn. A server draft with `lifecycle=active` is the active
composer mode. In that mode, edits and plan changes keep the existing autosave;
preview, commit, cancel and restart use the structural workflow. Commit and
cancel return the composer to normal mode, while restart retains active mode.
No automatic draft creation occurs on session load or after commit.

The trade-off is that a malicious or non-UI client may still call the ordinary
message transport during an active draft; REQ-0054 constrains the composer, and
adding transport-wide policy would be a larger API convention change.

## Consequences

- Positive: normal chat/slash dispatch and draft planning cannot share one
  submission callback; existing backend contracts, API helpers and `ws.ts`
  remain unchanged.
- Negative: the accepted automatic first-submission behavior is replaced by an
  explicit Start turn interaction; server drafts are resumed by clicking Start.
- Positive: the existing uncommitted slash picker, separator preservation and
  backend prompt-whitespace work remains in scope exactly as-is; no
  slash-autosave expansion is needed.
- Follow-up/spec handoff: one repair WP, `frontend/src/App.tsx`,
  `frontend/src/components/Composer.tsx`, `frontend/src/App.turnLifecycle.test.tsx`
  and `frontend/src/components/Composer.test.tsx`. Tests must prove initial normal
  mode, normal plain/slash WebSocket dispatch, Start-bound draft mode, no normal
  or slash-picker dispatch while active, retained trailing-space autosave,
  explicit Commit/Cancellation exit, and no post-commit auto-start. Do not
  modify `frontend/src/lib/api.ts`, `frontend/src/lib/ws.ts`, `app/api/v1/turn.py`,
  `app/services/turn_workflow_service.py`, `app/schemas/turn.py`, or the current
  backend slash-autosave tests unless a failing test proves a direct coupling.

## Pattern Impact

Uses PAT-ARCH-016 and PAT-ARCH-022. Human sign-off is required before amending
accepted PAT-ARCH-022: replace “First prompt submission creates or resumes” with
“Start turn explicitly creates or resumes; normal form submission remains the
ordinary chat/slash path,” and state that commit/cancel leave active turn mode.
No new pattern is created and PAT-ARCH-022 is not modified by this proposal.
