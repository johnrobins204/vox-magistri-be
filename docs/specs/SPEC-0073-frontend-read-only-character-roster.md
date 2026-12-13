---
id: SPEC-0073
requirement: REQ-0082
adr: ADR-0056
status: draft
date: 2026-12-13
---

# Frontend read-only character roster

## 1. Requirement

[REQ-0082](../requirements/LOG.md#L88); [ADR-0056](../adr/0056-frontend-read-only-character-roster.md) (proposed).

- Load one complete character-list GET and keep the returned records in React memory.
- Render the complete roster and let any row select its already-loaded record for inspection.
- The roster and inspector are strictly read-only: no input fields, edit, save, discard, delete, draft, persistence, or mutation controls.
- Put this view on an independent frontend surface; do not repurpose the existing Character Builder or change active-hero, campaign, session, combat, or live-play flows.
- Change frontend code and tests only; the backend, API contract, database, and live-play behavior remain unchanged.

## 2. Test Spec

Write each package's tests first, observe the intended failure, implement it, and
rerun the package tests. Run `npm run test` and `npm run build` in `frontend/`.
Use Vitest and the existing jsdom/React harness, synthetic full-character records,
and stubbed network/storage boundaries. No stylesheet, dependency, backend, API
contract, database, or live-play test update is part of this spec.

All reads must end at `GET /api/v1/characters`. Tests must reject any request body
or non-GET character request, any browser-storage access added by the roster
feature, and any callback that could start or mutate a campaign, session,
character, combat state, or active hero. For App tests, let existing startup
storage reads settle before isolating roster effects. Test an empty list separately
from a failed load; an error is not a complete empty roster.

### WP-1

| ID | Exercise | Expected observable outcome | Target file |
|---|---|---|---|
| ROSTER-API-01 | Call the character-list helper with a configured base URL/token and a full nested response | Exactly one authenticated `GET /api/v1/characters` has no body; the `{ characters: [...] }` envelope and every nested value are returned unchanged | `frontend/src/lib/api.test.ts` |
| ROSTER-API-02 | Return a successful empty envelope, then a non-2xx `detail`, then a rejected network request | The empty array resolves; both failures reject with their observable messages and neither is converted to an empty roster | `frontend/src/lib/api.test.ts` |

### WP-2

| ID | Exercise | Expected observable outcome | Target file |
|---|---|---|---|
| ROSTER-VIEW-01 | Open the view with a full list containing duplicate names, select each distinct ID, and inspect a deeply nested record | All rows remain present in response order; every ID is selectable; the selected complete record, including nested keys, metadata, nulls, false, zero, and empty collections, is visible without another request or value normalization | `frontend/src/components/CharacterRosterModal.test.tsx` |
| ROSTER-VIEW-02 | Open in loading state, fail a load, retry, then return a genuinely empty list | Loading, error/Retry, and successful empty states are distinct; failure never claims completeness; retry causes the next single list read; each row selection causes no request | `frontend/src/components/CharacterRosterModal.test.tsx` |
| ROSTER-VIEW-03 | Inspect populated and empty records and attempt to find mutation affordances or persistence side effects | There are no text inputs, editable controls, edit/save/discard/delete controls, storage calls, POST/PATCH/PUT/DELETE requests, or mutation callbacks; closing and reopening discards selection state and retains no character copy | `frontend/src/components/CharacterRosterModal.test.tsx` |
| ROSTER-VIEW-04 | Use duplicate-name buttons and Escape from roster and inspection states | Named row controls distinguish equal names by ID; Escape from inspection returns focus to its row; Escape from the roster closes the view | `frontend/src/components/CharacterRosterModal.test.tsx` |

### WP-3

| ID | Exercise | Expected observable outcome | Target file |
|---|---|---|---|
| ROSTER-APP-01 | Use the real menu to open and close Character Roster while an existing session and active hero are restored | The independent read-only roster opens and closes; the active hero, session, combat state, playboard region IDs/order, and existing Character Builder action remain unchanged | `frontend/src/App.characterRoster.test.tsx` |
| ROSTER-APP-02 | Open the view, select an arbitrary character, retry after a failed read, and close it while watching frontend boundaries | The app performs only the permitted list GETs; no storage write, character/session/combat write, WebSocket send, campaign-entry prompt, or live-play callback occurs, and no selected record becomes the active hero | `frontend/src/App.characterRoster.test.tsx` |

## 3. Work Packages

### WP-1: Add the typed character-list read

- **Code-writer:** React Developer
- **Files:** `frontend/src/types.ts`, `frontend/src/lib/api.ts`, `frontend/src/lib/api.test.ts`
- **Inputs:** The checked-in [OpenAPI contract](../api/openapi.json) defines authenticated `GET /api/v1/characters`, the `{ characters: [...] }` envelope, and the full `CharacterResp`; `frontend/src/lib/api.ts` already owns base-URL, bearer-header, JSON, and request-error handling.
- **Outputs:** Frontend types for `CharacterResp` and `CharacterListResp`, plus `listCharacters(): Promise<CharacterListResp>` in `frontend/src/lib/api.ts`; tests in `ROSTER-API-01` and `ROSTER-API-02`.
- **Acceptance criteria:** Align the top-level read type with OpenAPI while retaining the complete nested JSON shape, including `id`, `identity`, `proficiencies`, `hit_points`, `ac`, `abilities`, `conditions`, `treasure`, `notes`, `inventory`, `mounts_and_vehicles`, `strongholds`, `ruleset`, `economy_profile`, `spellcasting`, `progression`, `skills`, and `updated_at`. Do not alias this read model to the flat `CharacterIn` write payload or introduce a parallel domain model. Issue no body and no explicit or implicit mutation method. Return the envelope unchanged, let HTTP/network errors reject, and add no storage, callback, normalization, or backend behavior. Pass WP-1's Test Spec subsection.
- **Patterns used/created:** [PAT-ARCH-005](../patterns/architecture/PAT-ARCH-005-http-api-contract.md) (unchanged); none created.

### WP-2: Build the complete read-only roster inspector

- **Code-writer:** React Developer
- **Files:** `frontend/src/components/CharacterRosterModal.tsx` (new), `frontend/src/components/CharacterRosterModal.test.tsx` (new)
- **Inputs:** `listCharacters()` from `frontend/src/lib/api.ts` returns the complete `CharacterListResp`. The component receives `open` and `onClose`; existing modal, roster, heading, and button class names are available. It performs one list read on each closed-to-open transition or explicit retry and owns only transient loading/error/selection state.
- **Outputs:** An accessible `CharacterRosterModal` that lists the full response and displays the selected full record in the same independent modal; no stylesheet, data helper, persistence helper, or mutation helper is produced. Tests implement ROSTER-VIEW-01 through ROSTER-VIEW-04.
- **Acceptance criteria:** Keep list response order and one row per returned record. Give duplicate names distinguishable accessible row names using the character ID, and select by exact ID. Selection reads the already-loaded object and never fetches detail. Render all supplied values, including every nested object/array entry, explicit nulls, false, zero, empty arrays/objects, IDs, ruleset, and server timestamps; no schema field may be intentionally omitted, flattened away, or replaced with an invented default. Reuse existing modal/list/heading classes without changing CSS.
  Render loading, request error with Retry, and a successfully empty roster as separate states. Ignore a stale response after close or a superseded retry. Escape from a selected record returns to the roster and restores focus to its row; Escape from the roster closes via `onClose`. The modal must contain no `<input>`, `<textarea>`, `<select>`, edit/save/draft/discard/delete action, localStorage/sessionStorage access, remote write, or mutation callback. Closing, changing selection, and reopening may leave only transient React state and must not persist a character copy. Pass WP-2's Test Spec subsection.
- **Patterns used/created:** [PAT-ARCH-005](../patterns/architecture/PAT-ARCH-005-http-api-contract.md) (consume the canonical read shape) and [PAT-ARCH-016](../patterns/architecture/PAT-ARCH-016-stable-semantic-playboard-zones.md) (the independent modal does not alter playboard identities); none created.

### WP-3: Wire the independent roster menu surface

- **Code-writer:** React Developer
- **Files:** `frontend/src/components/Menu.tsx`, `frontend/src/App.tsx`, `frontend/src/App.characterRoster.test.tsx` (new)
- **Inputs:** `CharacterRosterModal` receives `open` and `onClose` and owns the list GET plus read-only selection described in WP-2. The menu and App already have separate character-builder, campaign, active-hero, session, combat, and playboard flows; those handlers are not inputs to the roster.
- **Outputs:** A distinct `character-roster` `MenuAction` and visible Character Roster item, App-owned open state, and real-menu integration coverage for ROSTER-APP-01 and ROSTER-APP-02.
- **Acceptance criteria:** Opening Character Roster mounts only `CharacterRosterModal`; selecting, retrying, returning, and closing it must not invoke the existing builder save/select/delete handlers, change the active hero, start a session or campaign, update combat, send a WebSocket message, alter browser storage, or issue any request other than the modal's permitted character-list GETs. Keep the existing Character Builder action and all current creation/edit/play behavior unchanged because changing those flows is explicitly outside REQ-0082. Preserve playboard IDs, labels, and source order. No backend or stylesheet file is edited. Pass WP-3's Test Spec subsection.
- **Patterns used/created:** [PAT-ARCH-016](../patterns/architecture/PAT-ARCH-016-stable-semantic-playboard-zones.md) (unchanged); none created.

## 4. Other Details (at most ten lines)

- **Risks:** A large complete response can delay first visibility, and a generic full-data renderer must not hide falsy or empty nested values.
- **Rollback plan:** Revert the frontend type, menu, modal, and test changes; no data migration or backend rollback is needed.
- **Patterns applied/created:** PAT-ARCH-005 and PAT-ARCH-016 unchanged (accepted); no new or changed pattern.
- **Non-goals:** Character edits, drafts, saves, deletes, local or remote persistence, sync/conflict handling, character/session/combat mutations, campaign entry, active-hero changes, backend/API contract changes, live-play changes, dependencies, and CSS implementation.
