---
id: SPEC-0039
requirement: REQ-0051
adr: ADR-0033
status: draft
date: 2026-12-05
---

# New Campaign session bootstrap

## 1. Requirement

[REQ-0051](../requirements/LOG.md#req-0051); [ADR-0033](../adr/0033-new-campaign-session-bootstrap.md)
(proposed, Option A).

- Session creation is the one server-owned boundary for a required campaign
  prompt plus at most 12 selected canon world-entity references; the originals
  MUST be linked, never copied or rewritten.
- Prompt suggestion is a separate non-persistent, authenticated one-shot action
  through the inference service. A failed suggestion MUST NOT change campaign or
  session state.
- Opening narration MUST use the retained prompt and fresh data for the exact
  linked entities, remain idempotent, and be a normal narrative `Game Table` row.
- The client MUST keep the current session, socket, messages, composer draft,
  world/explorer state and modal draft intact until a complete opening is ready.
- If opening fails after creation, retain that inactive session id and retry the
  same idempotent opening rather than create a second session.

## 2. Test Spec

Backend tests run offline with `TestClient`, an in-memory or migrated SQLite store,
and a stubbed inference service. Frontend tests run with Vitest/jsdom; no Ollama,
real network call, or broad snapshot is required.

### WP-1

| ID | Exercises | Expected observable outcome | Target |
|---|---|---|---|
| T-1.1 | v8 migration | A v8 file reaches v10, keeps sessions/entities/messages, gains nullable `sessions.campaign_prompt` and the link table, reopens no-op | `tests/test_store_migration.py` |
| T-1.2 | Atomic setup persistence | `create_session` stores the prompt and unique links; `get_campaign_setup` returns fresh `{prompt, selected_entity_ids}` data | `tests/test_campaign_setup_store.py` |
| T-1.3 | Rollback and visibility | An unknown entity rolls back the session and all links; another session sees a linked old-session entity through `list_entities` without cloning or changing its owner | `tests/test_campaign_setup_store.py` |
| T-1.4 | Fresh linked reads | Updating an original is visible from the new session; deleting it removes the link without deleting either session | `tests/test_campaign_setup_store.py` |

### WP-2

| ID | Exercises | Expected observable outcome | Target |
|---|---|---|---|
| T-2.1 | Pure suggestion builder | The model prompt includes the brief, optional hero, and exact selected canon entities, and asks for only a reusable campaign premise | `tests/test_campaign_prompt.py` |
| T-2.2 | Suggestion endpoint | `POST /api/v1/campaigns/prompt-suggestion` returns `{prompt}` from one `inference.generate` call and performs no session/entity/message write | `tests/test_campaign_prompt_api.py` |
| T-2.3 | Closed/bounded request | Extra fields, blank over-limit output, duplicate/unknown/non-canon ids, and over-12 selections fail with 422 or 502; inference is not called for invalid input | `tests/test_campaign_prompt_api.py` |
| T-2.4 | Contract drift | OpenAPI contains the typed request/response and protected route, and no prompt text appears in logs | `tests/test_campaign_prompt_api.py`, `docs/api/openapi.json` |

### WP-3

| ID | Exercises | Expected observable outcome | Target |
|---|---|---|---|
| T-3.1 | Legacy create | `POST /api/v1/sessions` with no body or only `character` still returns 201 and persists legacy behavior | `tests/test_campaign_setup_api.py` |
| T-3.2 | Campaign create | A closed `campaign_setup` object persists through the store's atomic create operation and 201 response | `tests/test_campaign_setup_api.py` |
| T-3.3 | Invalid setup | Empty/over-8,000 prompt, duplicates, over-12 ids, unknown or non-canon entity, or extra field yields 422 and leaves no session | `tests/test_campaign_setup_api.py` |
| T-3.4 | Wire contract | OpenAPI and request validation expose only `prompt` and `selected_entity_ids` inside `campaign_setup` | `tests/test_campaign_setup_api.py`, `docs/api/openapi.json` |

### WP-4

| ID | Exercises | Expected observable outcome | Target |
|---|---|---|---|
| T-4.1 | Campaign-aware opening | The pure opening builder includes the saved prompt and supplied fresh canon entities while remaining usable without a setup | `tests/test_opening_narration.py` |
| T-4.2 | Exact selection | Opening receives only the session setup's linked ids, not unrelated visible lore; an entity edited after setup supplies its fresh name/notes | `tests/test_turn_api.py` |
| T-4.3 | Persisted/idempotent opening | One narrative assistant row with `meta.kind="narrative"` is created, and a second request returns the same response and row | `tests/test_turn_api.py` |
| T-4.4 | Failure/retry | Model failure gives 502, creates no message, and a later successful call creates exactly one opening | `tests/test_turn_api.py` |

### WP-5

| ID | Exercises | Expected observable outcome | Target |
|---|---|---|---|
| T-5.1 | Narrative continuity | A queued `/narrate` turn includes the persisted campaign prompt in the narrator system prompt and uses it as world-selection query context | `tests/test_campaign_setup_narrator.py` |
| T-5.2 | Side-chat isolation | Plain side chat does not receive the campaign setup section and still uses the existing ADR-0017 path | `tests/test_campaign_setup_narrator.py` |
| T-5.3 | Linked lore availability | A linked entity owned by the prior session remains eligible for bounded narrator world selection; no clone is created | `tests/test_campaign_setup_narrator.py` |
| T-5.4 | Output classification | The reply remains one normal narrative assistant message and prompt text is absent from logs | `tests/test_campaign_setup_narrator.py` |

### WP-6

| ID | Exercises | Expected observable outcome | Target |
|---|---|---|---|
| T-6.1 | Session/create request | The typed client posts character plus `campaign_setup` once, and omitting both preserves the legacy no-body request | `frontend/src/lib/campaignApi.test.ts` |
| T-6.2 | Suggestion/open requests | Suggestion and opening call the exact authenticated routes and return the typed JSON shapes | `frontend/src/lib/campaignApi.test.ts` |
| T-6.3 | Error behavior | FastAPI string detail is surfaced consistently by all campaign helpers; malformed/non-JSON errors keep the existing fallback | `frontend/src/lib/campaignApi.test.ts` |
| T-6.4 | Runtime build | New wire types accept the exact backend contracts and `npm run build` succeeds | `frontend/src/lib/campaignApi.test.ts` |

### WP-7

| ID | Exercises | Expected observable outcome | Target |
|---|---|---|---|
| T-7.1 | Modal conventions | “New Campaign” is an accessible dialog with close/backdrop/Escape behavior, labeled prompt, generate/start actions, status and error regions | `frontend/src/components/NewCampaignModal.test.tsx` |
| T-7.2 | Selection and custom input | Canon entities are selectable with name/kind; pending/rejected rows are absent; the custom prompt and at most 12 checkbox selections are submitted unchanged | `frontend/src/components/NewCampaignModal.test.tsx` |
| T-7.3 | Generate behavior | Generate calls once with brief/selection, shows progress, and replaces the prompt only on success; failure or close/reopen retains the user's draft | `frontend/src/components/NewCampaignModal.test.tsx` |
| T-7.4 | Retained session | With `pendingSessionId`, edits are locked, the action says “Retry opening”, and retry submits the unchanged setup without recreating client data | `frontend/src/components/NewCampaignModal.test.tsx` |

### WP-8

| ID | Exercises | Expected observable outcome | Target |
|---|---|---|---|
| T-8.1 | Existing flow entry | “new-tale” opens the New Campaign modal and makes no create/open request until Start; the menu remains the existing UX entry point | `frontend/src/App.newCampaign.test.tsx` |
| T-8.2 | Non-destructive wait | Creating/opening does not clear or replace current messages, composer draft, entities, selection, localStorage or socket before opening succeeds | `frontend/src/App.newCampaign.test.tsx` |
| T-8.3 | Atomic switch | After opening and message-list success, the app switches session once, stores the new id, shows the opening in Game Table, commits the pending hero, and preserves the composer draft | `frontend/src/App.newCampaign.test.tsx` |
| T-8.4 | Failure/retry and concurrency | Create failure creates no pending id; opening/list failure retains one id, draft and old UI, and retry opens/loads that id without a second create even under rapid double-submit | `frontend/src/App.newCampaign.test.tsx` |

## 3. Work Packages

### WP-1: Persist campaign setup and referenced lore atomically

- **Files:** `app/services/repos.py`, `app/type_defs.py`,
  `tests/test_campaign_setup_store.py` (new), `tests/test_store_migration.py`.
- **Inputs:** Current schema is v8; `SqliteSessionStore` is the single
  session/world API and `world_entities` may be global or session-owned.
  `CampaignSetup` data is `{"prompt": str, "selected_entity_ids": list[str]}`.
- **Outputs:** Add migration 9 for nullable `sessions.campaign_prompt TEXT` and
  migration 10 for
  `session_campaign_entities(session_id, entity_id, position, PRIMARY
  KEY(session_id, entity_id), UNIQUE(session_id, position))` with cascading
  foreign keys. Extend `create_session` to accept optional `campaign_setup` and
  insert session/prompt/all ordered links in one locked transaction; add
  `get_campaign_setup(session_id)` returning the exact shape or `None`.
  `list_entities(session_id)` also returns linked rows while retaining
  global/current-owner rows; reads return fresh values.
- **Acceptance criteria:** Satisfy T-1.1 through T-1.4. Duplicate ids are written
  once in first-seen order, unknown entities roll back everything, existing
  callers without setup are unchanged, and link deletion/foreign-key behavior
  never mutates the original entity. Unknown sessions raise `KeyError`. Update
  the `SessionStore` Protocol without compatibility `getattr` fallbacks.

### WP-2: Add the closed prompt-suggestion action

- **Files:** `app/schemas/v1.py`, `app/intelligence/prompt_builders.py`,
  `app/services/campaign_setup.py` (new), `app/api/v1/campaign.py` (new),
  `app/api/v1/__init__.py`, `app/factory.py`, `tests/test_campaign_prompt.py`
  (new), `tests/test_campaign_prompt_api.py` (new), `docs/api/openapi.json`.
- **Inputs:** `CharacterIn` and `WorldStore` already exist. Input ids are UUID-like
  bounded strings; `campaign_setup.prompt` is trimmed, 1–8,000 characters and
  `selected_entity_ids` contains 0–12 unique items. Suggestion input is a
  trimmed optional `brief` of at most 4,000 characters, optional `character`,
  and selected ids.
- **Outputs:** Closed `CampaignSetupIn`, `CampaignPromptSuggestionReq`, and
  `CampaignPromptSuggestionResp`. Add
  `resolve_campaign_entities(store, ids)` and pure
  `build_campaign_prompt_suggestion_prompt(brief, character, entities)` helpers.
  Mount authenticated
  `POST /api/v1/campaigns/prompt-suggestion`; resolve fresh canon rows in input
  order, call only `inference.generate`, trim and bound the result, and return it.
  This action MUST perform no writes.
- **Acceptance criteria:** Satisfy T-2.1 through T-2.4. Unknown, duplicate, or
  non-canon selections and invalid bodies are 422; unavailable inference is
  503; empty/over-limit model output or model failure is 502. Invalid input is
  rejected before inference, model transport remains service-owned, and
  prompt/brief/entity notes are never logged. Refresh checked-in OpenAPI.

### WP-3: Accept setup in the session boundary

- **Files:** `app/api/v1/session.py`, `tests/test_campaign_setup_api.py` (new),
  `docs/api/openapi.json`.
- **Inputs:** `SessionCreateReq` now has optional `campaign_setup` from WP-2,
  with exact fields `prompt` and `selected_entity_ids`. The store accepts
  `create_session(..., campaign_setup=...)`; `resolve_campaign_entities` resolves
  ordered canon rows and raises a typed client-safe setup error.
- **Outputs:** Extend only `POST /api/v1/sessions`: when setup is present, validate
  every selected entity before allocating/persisting the session, then pass the
  unchanged setup to one store create call. Requests without setup retain their
  current optional-body and 201/`Location` behavior.
- **Acceptance criteria:** Satisfy T-3.1 through T-3.4. Invalid setup is 422 and
  no session is left behind; logging records only counts/ids-safe metadata, not
  prompt contents. The response remains `{session_id, capabilities}` and
  character serialization is unchanged. Refresh OpenAPI.

### WP-4: Ground one idempotent opening in retained setup

- **Files:** `app/services/opening_narration.py`, `app/api/v1/turn.py`,
  `tests/test_opening_narration.py`, `tests/test_turn_api.py`,
  `docs/api/openapi.json`.
- **Inputs:** `store.get_campaign_setup(session_id)` returns
  `{prompt, selected_entity_ids}` or `None`; the world store exposes fresh
  entities; `OpeningNarrationResp` remains the established response shape.
  Existing opening idempotency and narrative `meta.kind` behavior are retained.
- **Outputs:** Give `build_opening_narration_prompt` an optional campaign prompt,
  include it as scenario context and select fresh canon entities from the
  exact setup ids in submitted order. `open_session` MUST prefilter current
  entity rows with that id set and use one model call only when the session has
  no opening/history; persist the result through the existing store method.
- **Acceptance criteria:** Satisfy T-4.1 through T-4.4. No setup preserves the
  old prompt behavior. Repeated success returns the same persisted row; a model
  error becomes 502 with no message. Selected links are never copied, and
  changed/deleted entity state is observed on a fresh retry.

### WP-5: Carry campaign context into narrative central chat

- **Files:** `app/intelligence/prompt_builders.py`,
  `app/services/inference_service.py`, `tests/test_campaign_setup_narrator.py`
  (new).
- **Inputs:** Narrative turns are `/narrate <text>`; plain chat uses the side-chat
  pipeline. `SessionStore.get_campaign_setup` is available. The world store
  already exposes linked references through `list_entities(session_id)`, and
  PAT-ARCH-003 owns bounded world selection.
- **Outputs:** Add a pure bounded campaign-system section. During `/narrate`,
  append the persisted prompt to the narrator system prompt and to the texts
  used by the existing bounded world selector; do not add it to plain side chat,
  slash tools, logs, or message storage. Linked entities remain ordinary
  candidates in the existing world API, with fresh values.
- **Acceptance criteria:** Satisfy T-5.1 through T-5.4. The existing locked
  worker remains the only model transport; no second prompt/history pipeline is
  created. Missing setup is a no-op and setup read/world injection failure stays
  fail-soft. Narration reply and world-mining metadata/classification remain
  unchanged.

### WP-6: Add typed frontend campaign API contracts

- **Files:** `frontend/src/types.ts`, `frontend/src/lib/api.ts`,
  `frontend/src/lib/campaignApi.test.ts` (new).
- **Inputs:** Backend contracts are: create accepts optional `campaign_setup:
  {prompt, selected_entity_ids}`; suggestion is authenticated
  `POST /api/v1/campaigns/prompt-suggestion` with `{brief, character,
  selected_entity_ids}` returning `{prompt}`; opening is authenticated
  `POST /api/v1/sessions/{id}/opening` returning the existing opening shape.
- **Outputs:** Add the corresponding request/response TypeScript types.
  Extend `createSession(character?, campaignSetup?)`, add
  `generateCampaignPrompt(req)`, and add `openSession(sessionId)`, all using the
  established base URL, headers and `parseJson` behavior.
- **Acceptance criteria:** Satisfy T-6.1 through T-6.4. Existing `createSession()`
  requests remain valid; helpers do not perform localStorage or React state
  changes, do not retry/create concurrently by themselves, and expose no
  duplicate endpoint spelling.

### WP-7: Build the accessible New Campaign modal

- **Files:** `frontend/src/components/NewCampaignModal.tsx` (new),
  `frontend/src/components/NewCampaignModal.test.tsx` (new),
  `frontend/src/index.css`, `frontend/src/styles/new-campaign-modal.css` (new).
- **Inputs:** The component receives `open`, current `character`,
  `entities`, nullable `pendingSessionId`, `onClose`,
  `onGenerate(brief, selectedIds): Promise<string>` and
  `onStart(setup): Promise<void>`. The exact `setup` is
  `{prompt, selected_entity_ids}`; canonical entities are selectable.
- **Outputs:** Render a modal using the existing backdrop/panel/header/action
  conventions with a prompt textarea, “Generate prompt”, directly listed
  canon-only checkboxes, readable progress/error status, Start and
  close/backdrop/Escape controls. Preserve controlled draft/selection while
  mounted, prevent stale generation overwrite while busy, and lock fields with
  “Retry opening” when a pending id exists.
- **Acceptance criteria:** Satisfy T-7.1 through T-7.4. The custom prompt is
  required and limited to 8,000 characters; selection is limited to 12 and
  pending/rejected rows are not offered. Failed requests preserve values and do
  not close the modal; successful Start remains in-flight until `onStart`
  resolves. No API request, session/localStorage mutation, World Builder
  ownership, or replacement playboard surface belongs in this component.

### WP-8: Orchestrate non-destructive campaign switching

- **Files:** `frontend/src/App.tsx`, `frontend/src/components/Menu.tsx`,
  `frontend/src/App.newCampaign.test.tsx` (new).
- **Inputs:** WP-6 clients provide `generateCampaignPrompt`, `openSession`, and
  `createSession`; WP-7 mounts with the stated props. The existing `new-tale`
  action starts a new session and character save/select/delete handlers reuse
  that flow. Central chat consumes `listMessages` results, and a socket exists
  only for the active `sessionId`.
- **Outputs:** Replace immediate `startNewSession` clearing with openable
  `NewCampaignModal` state and explicit pending hero. On Start, create once,
  remember `pendingSessionId`, call opening, then load the new history. Only
  after all three complete may the app store/switch the id, commit the pending
  hero, render Game Table, close/reset the modal, and let the existing socket
  effect reconnect. Visible menu identity becomes “New Campaign” while retaining
  the `new-tale` action key.
- **Acceptance criteria:** Satisfy T-8.1 through T-8.4. Before success, do not
  clear/replace messages, composer draft, entities, explorer/focus/selection,
  localStorage, active tab/session/socket, or dialog draft. Any create/open/list
  failure stays in the modal; opening/list retry skips create and preserves the
  same setup. Guard rapid double-submit. Character roster edits remain saved,
  while the active hero changes only on successful campaign switch. No alternate
  storage, compensation endpoint, copied lore, or second chat flow is added.

## 4. Other Details (at most ten lines)

- **Risks:** prompt/link bounds may be restrictive; failure after creation leaves
  an inactive valid session, and entity edits/deletion must be reflected fresh.
- **Rollback plan:** revert route/client/modal changes and retain additive schema;
  old sessions remain readable and old create/open flows continue unchanged.
- **Patterns applied/created:** PAT-ARCH-001/002/003/004/005/008/012/013/016/017
  and PAT-CODE-001 (accepted); none created.
- **Non-goals:** campaign names, campaign editing/deletion APIs, lore cloning,
  generalized workflow orchestration, replacing World Builder/Explorer, or
  changing the ADR's proposed status.
