---
id: ADR-0022
status: proposed
date: 2026-12-02
requirement: REQ-0039
supersedes: null
superseded_by: null
---

# Make the active hero optional and classify encounter load absence

## Context

The frontend and session API already support hero-less play: `sessions.character` is
nullable and `createSession` sends no character when given `null` (ADR-0008).
`frontend/src/lib/roster.ts` currently changes that explicit choice implicitly:
`resolveActive` falls back to the first roster entry even when the stored active id
is absent or stale. `frontend/src/App.tsx` uses the same helper for both the rail and
new-session startup.

The encounter GET contract is also currently flattened by the client.
`CombatTracker.tsx` catches every `getEncounter` rejection and renders the setup view,
while `api.ts` converts all non-success responses into an ordinary `Error`.
The server distinguishes an expected 404 (`EncounterService.get`) from authentication
401 (`app/deps.py`) and from 5xx/service failures. A retryable read state must therefore
preserve the response classification.

The repo-local frontend has a committed lockfile, and CI currently validates only the
Python job. The Copilot instruction and CI work are small direct edits; neither requires
a new abstraction or dependency. Existing WIP must be left intact.

## Decision Drivers

Weights use High = 3, Medium = 2, Low = 1.

| Dimension | Weight | Why it matters here |
|---|---:|---|
| Simplicity / smallest-edit fit | 3 | A solo maintainer should not need a new startup workflow for this repair |
| Reversibility | 3 | Hero policy is persisted in the browser and should remain easy to change |
| Maintainability for one person | 3 | Display, session creation, combat, and attacks must not infer different heroes |
| Reuse of patterns/dependencies | 2 | ADR-0008, the nullable session character, and the existing API are already available |
| Fun / learning value | 2 | Optional character creation should not block the prototype, while a chosen hero remains useful |
| Performance / scalability | 1 | These alternatives add no material request volume and scale is not a goal |
| Security hardening | 1 | The existing development bearer token is unchanged; no broader hardening is in scope |
| Explicit state consistency | 3 | REQ-0039 requires UI and startup to implement one recorded mandatory/optional rule |

## Considered Options

1. **Explicitly optional hero.** An exact stored active id selects a roster member;
   absent or stale id means the placeholder is displayed, `sendableHero` returns
   `null`, and new sessions are hero-less. Preserve the existing option to select a
   real hero before starting a new tale.
2. **Mandatory hero.** Auto-select or block startup until a roster entry exists, and
   keep character, combat, and attack actions unavailable until then.
3. **Implicit first-roster default (status quo).** Keep `resolveActive` falling back to
   the first roster entry even when no active id is stored.

All options retain the narrow encounter contract: `getEncounter` handles HTTP 404 as
`null`; other non-success responses and fetch failures reject. `CombatTracker` renders
setup only after a successful null result, and shows a local error with Retry otherwise.
CI runs `npm ci` and `npm run build` against `frontend/package-lock.json`.

## Rubric Scoring

Scores are 1 (poor) to 5 (strong); each maximum score is 5.

| Option | Simplicity ×3 | Reversibility ×3 | Maintainability ×3 | Reuse ×2 | Fun ×2 | Perf ×1 | Security ×1 | State consistency ×3 | Weighted total |
|---|---|---|---|---|---|---|---|---|---|
| 1. Explicitly optional | 5: only the roster resolution rule changes | 5: nullable API and stored roster remain unchanged | 5: one exact active-id rule serves UI and startup | 5: matches ADR-0008's accepted nullable character path | 4: immediate play without a hero and explicit choice remain available | 5: no new request or data shape | 5: uses the existing token path | 5: absent or stale active id has the same meaning everywhere | **88** |
| 2. Mandatory hero | 2: needs startup blocking or auto-provisioning plus UX changes | 3: changing persisted selection later affects blocked users | 3: every session entry path must enforce the new gate | 2: the API and ADR-0008 already support `null` rather than requiring a gate | 4: prompts character ownership, but delays use of the prototype | 5: no new request in steady state | 5: token behavior is unchanged | 5: a valid hero becomes the one explicit invariant | **61** |
| 3. Implicit first-roster default | 5: no active-hero code change | 5: retains current localStorage behavior | 2: a stale/missing id silently means a different roster item is active | 4: reuses the current helper and nullable API | 3: fast startup, but the chosen hero can change without an explicit selection | 5: no new request | 5: token behavior is unchanged | 3: UI and startup agree today, but the stored active id no longer describes the active hero | **69** |

## Decision Outcome

Choose **Option 1, explicitly optional**, with a weighted total of **88/90**. It is the
smallest policy consistent with the already-accepted optional `character` API and makes
the local active id authoritative without introducing startup gating. The trade is that
a roster with no valid active id shows the placeholder and creates hero-less sessions
until the player explicitly selects a character.

For encounter loading, `getEncounter` will return `null` only for an actual HTTP 404.
`CombatTracker` will own a retryable initial-load error state for rejected network,
authentication, and server requests; action errors continue to use the existing
top-level error path. This deliberately avoids a cross-application error-type refactor.

## Consequences

- Positive: startup, `CharacterPanel`, combat, and attacks agree on whether a real hero
  exists.
- Positive: a backend 404 displays encounter setup; 401, 5xx, and offline failures cannot
  be mistaken for absence.
- Positive: the workflow validates the checked-in React client with the existing lockfile.
- Negative: users with a missing or stale active id must select a roster entry before it
  is used in a new session.
- Follow-up risk: changing the active hero still starts a new tale, as accepted in
  ADR-0008. No hero mutability or stronger authentication is added.

## Pattern Impact

No pattern is created or changed. The decision uses accepted PAT-ARCH-005 for HTTP
contract behavior and refines the active-hero client implementation of ADR-0008 without
changing accepted PAT-ARCH-001 through PAT-ARCH-014.
