---
id: SPEC-0027
requirement: REQ-0039
adr: ADR-0022
status: draft
date: 2026-12-02
---

# Preserve WIP while fixing repository instructions, frontend CI, encounter loading, and optional active heroes

## 1. Requirement

REQ-0039; restatement in
[`docs/requirements/LOG.md`](../requirements/LOG.md) (row REQ-0039). ADR:
[ADR-0022](../adr/0022-optional-active-hero-and-encounter-load-state.md)
(status **proposed**).

- Preserve all existing WIP. Treat the deleted
  `.github/instructions/copilot-instructions.instructions.md` and the replacement
  `.github/copilot-instructions.md` as the inspected, in-progress file replacement;
  do not recreate, restore, or discard either side.
- The replacement instructions MUST describe the React client as the repository's
  `frontend/` directory, while retaining unrelated instruction content.
- Frontend CI MUST install from the lockfile with `npm ci` and verify `npm run build`.
- An encounter GET MUST return absence only for HTTP 404; other rejected loads MUST
  render a local error with Retry.
- The active hero is explicitly optional: only an exact valid stored ID enables a
  hero; absent or stale IDs render and start a new session without one.

## 2. Test Spec

Frontend behavior has no configured JavaScript test runner; do not add one. Run the
listed build checks in `frontend/` and perform each browser/network checklist. Static
repository checks run from the repository root. Each work-package implementer MUST
also inspect the existing worktree diff before editing its listed files and MUST not
reset, revert, overwrite, or restage unrelated changes.

### WP-1

| ID | Exercises | Expected observable outcome | Target file |
|---|---|---|---|
| T1.1 | Instruction-file replacement | `.github/copilot-instructions.md` exists and states that the React client is in `frontend/` within this repository; `.github/instructions/copilot-instructions.instructions.md` remains deleted; every unrelated section/content from the inspected replacement WIP remains present and accurate. | `.github/copilot-instructions.md`; deleted `.github/instructions/copilot-instructions.instructions.md` |
| T1.2 | CI frontend steps | The workflow has a Node setup step and frontend-scoped `npm ci` and `npm run build` steps using `frontend/package-lock.json`; existing Python setup, lint, format, and test steps remain. | `.github/workflows/ci.yml` |
| T1.3 | Clean frontend install/build | In `frontend/`, `npm ci` completes and `npm run build` exits 0 without changing dependency manifests or the lockfile. | `frontend/package-lock.json`; `frontend/package.json` |

### WP-2

| ID | Exercises | Expected observable outcome | Target file |
|---|---|---|---|
| T2.1 | Encounter client response classification | A GET response with status 404 resolves to `null`; 401/403/5xx responses reject; an offline/fetch rejection rejects. No other status is treated as absence. | `frontend/src/lib/api.ts` |
| T2.2 | First load with no encounter | While the request is pending, setup is not falsely shown as already loaded; after a 404, the setup UI appears with no error/retry state. | `frontend/src/components/CombatTracker.tsx` |
| T2.3 | Failed initial encounter load | For 401/403, 5xx, and an offline request, the tracker shows a distinct local load error with a Retry control; setup and encounter content are not shown; no global action-error path is used. | `frontend/src/components/CombatTracker.tsx` |
| T2.4 | Retry | Pressing Retry issues another encounter GET; a subsequent 404 shows setup, and a subsequent successful encounter shows that encounter. The prior error disappears. | `frontend/src/components/CombatTracker.tsx` |
| T2.5 | Session change and existing action errors | Changing `sessionId` discards stale loading/encounter state for the previous session. Start/update/advance/end failures continue to use the existing top-level error callback rather than the initial-load state. | `frontend/src/components/CombatTracker.tsx` |
| T2.6 | Frontend compilation and presentation | `npm run build` exits 0 and the new load/retry state is readable within the combat panel without layout overlap. | `frontend/src/index.css` |

### WP-3

| ID | Exercises | Expected observable outcome | Target file |
|---|---|---|---|
| T3.1 | Missing active ID | With a non-empty roster and no `vox.active_character`, the rail shows the existing placeholder/no-hero representation, no roster row is marked active, combat/attack hero actions stay disabled, and creating a new session sends no `character`. | `frontend/src/lib/roster.ts`; `frontend/src/App.tsx` |
| T3.2 | Stale active ID | With `vox.active_character` set to an ID absent from the roster, behavior is identical to T3.1; the first roster entry is not selected implicitly. | `frontend/src/lib/roster.ts`; `frontend/src/App.tsx` |
| T3.3 | Exact valid active ID | With the stored ID exactly matching a roster entry, that entry is active in the UI, hero-only combat/attack actions are enabled when otherwise available, and startup/New Tale sends that same entry as the session character. | `frontend/src/lib/roster.ts`; `frontend/src/App.tsx` |
| T3.4 | Explicit selection and deletion | Selecting a hero still deliberately sets its exact ID and starts a new tale after confirmation; deleting the active hero never silently resurrects another hero through fallback resolution. | `frontend/src/App.tsx` |
| T3.5 | Frontend compilation | `npm run build` exits 0 after the resolution-rule changes. | `frontend/src/lib/roster.ts`; `frontend/src/App.tsx` |

## 3. Work Packages

### WP-1: Preserve the instruction replacement and add frontend CI

- **Files:** `.github/instructions/copilot-instructions.instructions.md`
  (deleted existing WIP; keep deleted), `.github/copilot-instructions.md`
  (existing replacement WIP; edit), `.github/workflows/ci.yml` (edit).
  Read-only verification inputs: `AGENTS.md`, `frontend/package.json`,
  `frontend/package-lock.json`.
- **Inputs:** The worktree already contains the intended move away from the scoped
  old instruction file and toward the repository-level Copilot instruction file.
  The replacement holds the existing architecture, gaps, conventions, development,
  coworking, and token-lean sections; inspect both the worktree and the VCS baseline
  before changing it. The Python CI job currently performs checkout, Python setup,
  dependency installation, Ruff, Black, and pytest.
- **Outputs:** Change only the inaccurate client-location statement in the replacement
  to identify the React client as `frontend/` inside this repository, while preserving
  all unrelated instruction wording and the existing replacement structure. Keep the
  old instruction path deleted. Add a Node setup/configuration step that recognizes
  the checked-in frontend lockfile, then add frontend-scoped `npm ci` and
  `npm run build` validation to the existing workflow; retain every Python validation.
- **Acceptance criteria:** T1.1–T1.3 pass. No unrelated instruction is rewritten,
  the old scoped file is not restored, no package/dependency file is modified, and
  workflow triggers, permissions, and Python steps remain intact.
- **Patterns used/created:** none.

### WP-2: Separate encounter absence from retryable load failures

- **Files:** `frontend/src/lib/api.ts`,
  `frontend/src/components/CombatTracker.tsx`, `frontend/src/index.css`.
- **Inputs:** `getEncounter(sessionId)` currently uses the shared JSON parser and
  throws for every non-success response; `CombatTracker` currently turns every
  rejection into `null`. The encounter endpoint contract uses HTTP 404 for no
  encounter and returns an authenticated encounter for success. The component already
  keeps start/update/advance/end failures on its `onError` callback. No JavaScript
  test runner or additional dependency exists.
- **Outputs:** Change `getEncounter` to return `Promise<Encounter | null>` and resolve
  `null` only when the response status is exactly 404; all other non-success
  responses still reject through the existing error parsing, and fetch failures
  remain rejections. Add an initial-load state in `CombatTracker` with pending, ready,
  and error behavior: a session change starts pending and clears stale content, a
  successful value enters the setup/active view, and a rejection displays a local
  message plus Retry. Retry reruns the same GET and clears the error on successful
  retry. Add only the minimal combat-local styling needed to make the error state
  clear.
- **Acceptance criteria:** T2.1–T2.6 pass. Only a confirmed 404 displays no encounter;
  authentication, server, malformed-response, and network failures cannot fall
  through to setup. Retry is operable, session changes cannot display a stale prior
  encounter, and combat action errors retain their existing global error behavior.
- **Patterns used/created:** PAT-ARCH-005 (accepted) for explicit HTTP-response
  handling; no pattern created.

### WP-3: Enforce exact-ID optional active heroes across UI and startup

- **Files:** `frontend/src/lib/roster.ts`, `frontend/src/App.tsx`.
- **Inputs:** The roster is persisted in `vox.characters`, the active pointer in
  `vox.active_character`, and `createSession` already accepts `null` for a hero-less
  session. `PLACEHOLDER_CHARACTER` is the display-only representation used when no
  real hero is enabled. `App` uses roster helpers both for UI state and for bootstrap
  and New Tale session creation; a JavaScript unit-test runner is not configured.
- **Outputs:** Make active resolution authoritative by exact ID match: return the
  matching roster entry only when `activeId` names that roster entry, otherwise
  return the placeholder for display. Derive the sendable hero independently from
  the same exact-match rule so missing, empty, and stale IDs yield `null`. Ensure
  `App` uses this one rule for the rail, creator active marker, `hasCharacter`,
  bootstrap, and New Tale creation. Preserve deliberate selection and confirmed
  deletion flows, but never infer the first roster item from a failed resolution.
- **Acceptance criteria:** T3.1–T3.5 pass. A hero exists in the UI and is sent on
  session creation if and only if the stored ID exactly matches a current roster
  entry. Missing/stale IDs use the no-hero placeholder and disabled hero-only actions;
  they do not create a session with a roster fallback. Existing roster persistence
  and confirmed explicit-selection behavior remain intact.
- **Patterns used/created:** none; this is a local refinement of accepted optional
  session characters from ADR-0008.

## 4. Other Details (at most ten lines)

- **Risks:** A stale stored ID now removes an implicitly shown hero; an encounter retry can briefly clear visible tracker content.
- **Rollback plan:** Revert the package files only; retain the pre-existing instruction replacement and all unrelated WIP; no schema/data migration exists.
- **Patterns applied/created:** PAT-ARCH-005 (accepted) applied; no pattern changed or created.
- **Non-goals:** Authentication redesign, frontend test-runner addition, encounter action-error redesign, mandatory-hero gating, session mutability, dependency upgrades, or unrelated cleanup.
