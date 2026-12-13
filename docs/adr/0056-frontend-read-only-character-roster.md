---
id: ADR-0056
status: proposed
date: 2026-12-13
requirement: REQ-0082
supersedes: null
superseded_by: null
---

# Add a strictly read-only frontend character roster

## Context

[REQ-0082](../requirements/LOG.md) asks the frontend to expose the roster and a
complete sheet without entering a character-management or game-mutation workflow.
The backend already has the required read path, so the decision is how the frontend
loads and inspects that data while preserving existing live-play behavior.

| Finding | Evidence |
|---|---|
| Character list and detail reads already return the canonical character shape. | [Character routes](../../app/api/v1/characters.py) and [response schemas](../../app/schemas/character.py) |
| The canonical model contains identity, inventory, spellcasting, progression, skills, conditions, notes, and other complete sheet data. | [Character model](../../app/models/character/character.py) |
| The existing Character Builder owns local saving, deletion, and active-hero/session selection. | [CharacterCreator](../../frontend/src/components/CharacterCreator.tsx) and [App handlers](../../frontend/src/App.tsx) |
| Existing playboard region identities must remain stable. | [PAT-ARCH-016](../patterns/architecture/PAT-ARCH-016-stable-semantic-playboard-zones.md) |
| API reads use explicit typed response models and the checked-in contract. | [PAT-ARCH-005](../patterns/architecture/PAT-ARCH-005-http-api-contract.md) |

## Decision Drivers

| Dimension | Weight | Why it matters here |
|---|---:|---|
| Simplicity / smallest-edit fit | 3 | One read-only frontend feature is preferable to changing the builder or play flows. |
| Reversibility | 3 | The roster feature must be removable without migrating character data. |
| Maintainability for one part-time person | 3 | The UI should use one canonical response shape rather than mirror the character domain. |
| Reuse of patterns and dependencies | 2 | The existing authenticated API helper and modal styles should cover the read workflow. |
| Fun / learning value | 2 | A complete readable sheet is valuable, but mutation and synchronization work are explicitly excluded. |
| Performance / scalability | 1 | A list plus detail requests are possible; the existing list already returns complete records. |
| Security hardening beyond sane defaults | 1 | Reuse the existing authenticated GET path and avoid new client persistence. |
| Complete selection and inspection | 3 | Every roster entry must be selectable and expose its complete available data. |
| Read-only and play isolation | 3 | No edit, draft, persistence, mutation, active-hero, session, or live-play side effect may be introduced. |

## Considered Options

1. **Bulk read plus in-memory selection.** Fetch the complete character list once,
   render all records, and select an ID to inspect that already-loaded record in a
   read-only dialog or panel.
2. **List plus detail fetch.** Render records from the list, then GET the selected
   character when inspection opens.
3. **Status quo.** Keep the browser-local Character Builder as the only roster and
   continue tying row selection to starting a tale.

## Rubric Scoring

Scores are 1 (poor) to 5 (strong); weighted maximum is 105.

| Option | Simplicity ×3 | Reversibility ×3 | Maintainability ×3 | Reuse ×2 | Fun ×2 | Performance ×1 | Security ×1 | Coverage ×3 | Isolation ×3 | Total |
|---|---|---|---|---|---|---|---|---|---|---:|
| 1. Bulk read | 5 — one list request and one read-only view | 5 — selection is component state with no data migration | 4 — keeps one frontend type aligned to `CharacterResp` | 5 — uses the existing API helper, authenticated GET, and modal styles | 3 — delivers full inspection without extra systems | 5 — avoids a detail request for every selection | 4 — existing bearer path, with no new copy in browser storage | 5 — list records are full `CharacterResp` objects and every row can select one | 5 — inspection performs no write, save, or session action | **97** |
| 2. Detail fetch | 3 — adds detail loading, retry, and race-state handling | 4 — still client-only, but introduces request-lifecycle UI | 4 — reuses the same canonical shape, with two read states | 5 — uses both existing GET routes and the same frontend infrastructure | 3 — same visible result | 3 — selected records require an extra GET | 4 — uses the same authenticated path and no persistence | 5 — the existing detail route returns the complete record | 5 — reads remain side-effect free | **86** |
| 3. Status quo | 5 — no new work | 5 — no new state or data flow | 3 — the flat browser type omits much of the canonical model | 4 — reuses existing builder and local storage only | 2 — retaining the builder adds no full-sheet inspection | 5 — reads only local browser data | 3 — no new API read, but retains existing browser copies | 1 — only the local subset is shown and selection does not inspect a full sheet | 1 — current selection can start a session and the builder edits/saves/deletes | **65** |

## Decision Outcome

Choose **option 1, bulk read plus in-memory selection (97/105)**. The character
list endpoint already returns complete canonical records, so a second detail fetch
adds state and requests without filling a contract gap. The trade is that the list
view must wait for and handle one complete response before it can claim to show
the full roster.

- Add a frontend-only read API helper for the existing character list route and a
  frontend view for the roster plus selected character.
- Treat roster selection as a local UI concern: selecting an ID changes the
  inspected record only. Do not select an active hero, start a session, or invoke a
  live-play action.
- Render the complete available record, including nested identity, inventory,
  spellcasting, progression, skills, conditions, notes, and metadata, with no input
  controls or hidden edit/save/discard/delete affordances.
- Keep inspection data in React memory only. Do not write character data or drafts
  to `localStorage`, another browser store, or a remote endpoint.
- Leave the existing Character Builder, active-hero flow, backend, live-play code,
  API contracts, and playboard regions unchanged. Place the new read-only view in
  an independent UI surface rather than repurposing those existing flows.
- Fetch failure must not be represented as a complete empty roster; expose a
  loading/error state in the new view.

## Consequences

- **Positive:** all canonical characters can be inspected with one authenticated
  read, no synchronization model, and no changes outside the frontend.
- **Negative:** the frontend needs a read-model type/view broad enough to render the
  nested API response; list loading controls first visibility of the roster.
- **Follow-up:** tests should cover the complete roster, arbitrary-ID selection,
  complete nested-field visibility, no character/local-storage writes, no mutation
  requests, and no session/live-play callbacks. No backend or live-play test update
  is expected.

## Pattern Impact

- **Unchanged:** PAT-ARCH-005 governs the explicit character read models;
  PAT-ARCH-016 preserves the existing playboard regions while this roster uses an
  independent UI surface.
- No new or changed pattern is needed. This is one read-only frontend view, not a
  new shared persistence, mutation, or explorer convention.
