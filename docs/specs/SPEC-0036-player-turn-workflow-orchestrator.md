---
id: SPEC-0036
requirement: REQ-0047
adr: ADR-0030
status: draft
date: 2026-12-05
---

# Player turn workflow orchestrator

## 1. Requirement

[REQ-0047](../requirements/LOG.md#req-0047). ADR:
[ADR-0030](../adr/0030-player-turn-workflow-orchestrator.md) (proposed). Pattern:
[PAT-ARCH-020](../patterns/architecture/PAT-ARCH-020-player-turn-workflow.md) (proposed).

- A player turn is declared explicitly as one of `action`, `dialogue`, or `combination`
  (dialogue text plus one action); classification is a server-side shape check, not NLP,
  per ADR-0030/PAT-ARCH-020.
- This is orchestration only: it supports existing `roll` and `attack` primitives, not a
  complete 5e action economy. Movement and resource/action budgets remain a tracked follow-up.
- `TurnWorkflowService` dispatches only to existing roll, attack, narration, encounter, and
  mutation primitives through `ToolService`/domain services; it adds no mechanics.
- Opening narration for a fresh session is grounded using the existing `select_world_entities` /
  `build_world_section` helpers in `app/intelligence/prompt_builders.py` (canon-only, budgeted)
  before the narrator prompt is built; no new world-read API is added. Opening narration is
  intentionally requested separately after session creation and is idempotent, so a player sees
  the starting scene before submitting a declaration.
- The free-chat tab reuses the existing message pipeline and components, scoped to admin
  (`meta.kind == "admin"`) messages; it adds no transport.
- Turn declarations and their narration are persisted as ordinary session messages with
  `meta.kind = "narrative"` (PAT-ARCH-013) so recap/continuity (PAT-ARCH-003/ADR-0020) and world
  mention mining (PAT-ARCH-012) keep working unchanged.

## 2. Test Spec

Backend tests stub inference; frontend packages also run `npm run build`.

### WP-1

All tests in `tests/test_turn_workflow_classification.py`.

| ID | Exercises | Expected observable outcome |
|---|---|---|
| T-1.1 | `kind="action"` with an `action` payload, no `dialogue_text` | Validation succeeds; declaration carries exactly the action |
| T-1.2 | `kind="dialogue"` with `dialogue_text`, no `action` | Validation succeeds; declaration carries only dialogue |
| T-1.3 | `kind="combination"` with both `dialogue_text` and `action` | Validation succeeds; the declaration carries both |
| T-1.4 | `kind="action"` with `dialogue_text` present, or `kind="dialogue"` with `action` present | Raises `TurnWorkflowError` naming the mismatched field |
| T-1.5 | `kind="combination"` missing `dialogue_text` or missing `action` | Raises `TurnWorkflowError` |
| T-1.6 | `action.tool` outside `{"roll", "attack"}`, or `dialogue_text` >4096 chars (`MAX_INPUT_CHARS`) | Raises `TurnWorkflowError`/`ValidationError` before any I/O |

### WP-2

All tests in `tests/test_turn_workflow_service.py`.

| ID | Exercises | Expected observable outcome |
|---|---|---|
| T-2.1 | `kind="action"` with `action.tool="roll"`, stubbed `ToolService.invoke` and `inference.generate` | `execute()` calls `tool_service.invoke("roll", ...)` once, then `tool_service.invoke("narrate", ...)` once with text that includes the roll outcome, before returning |
| T-2.2 | `kind="combination"` with `action.tool="attack"` and `dialogue_text` set | Dispatch invokes `attack`, then `narrate` with both the dialogue text and attack outcome; result carries both |
| T-2.3 | `kind="dialogue"` only | No `roll`/`attack` invocation occurs; only `narrate` runs |
| T-2.4 | Active encounter present and request includes `advance=True` | After narration, `EncounterService.advance(session_id)` is called once and its result is in the returned payload |
| T-2.5 | No active encounter and `advance=True` | `advance` is called, its `EncounterError` is caught, and the result shows `advanced: False` (not raised) |
| T-2.6 | A stubbed `store.create_message` | Exactly two messages are written: the declaration (`role="user"`, `meta.kind="narrative"`) and the narration (`role="assistant"`, same kind, `meta.reply_to` the declaration's id) |
| T-2.7 | `ToolService.invoke` raises `ToolError` for the declared action | `execute()` re-raises as `TurnWorkflowError` with the tool's message; no narration call and no message is written |
| T-2.8 | Narration succeeds | A stubbed `world_store` receives exactly one `mine_reply` call for the new reply, matching `/narrate` mining behaviour (PAT-ARCH-012) |

### WP-3

All tests in `tests/test_opening_narration.py`.

| ID | Exercises | Expected observable outcome |
|---|---|---|
| T-3.1 | `build_opening_narration_prompt` with a character and a canon entity whose name/alias tokens match the character's name/species/lineage | The built prompt's world section includes that entity's rendered line |
| T-3.2 | No canon entities match | The function still returns a usable prompt with an empty world section (no `WORLD NOTES` block), never raising |
| T-3.3 | `POST .../opening` on a session with zero prior messages, stubbed inference | Response includes the grounded opening narration, persisted as the first assistant message |
| T-3.4 | Repeating `POST .../opening` or calling it on a session with prior messages | The stored opening narration is returned unchanged and no second assistant message is produced |
| T-3.5 | Valid `TurnDeclarationReq` body for an unknown `session_id` | `404` with `{"detail": "Session not found"}` (existing convention, PAT-ARCH-005) |
| T-3.6 | Body with a `kind`/field mismatch (per WP-1) | `400` with the `TurnWorkflowError` message as `detail` |
| T-3.7 | Full request through real `build_services()` wiring (inference stubbed via test fixtures) | `app/deps.get_turn_workflow_service()` returns a working `TurnWorkflowService`; route responds `200` |

### WP-4

All tests in `frontend/src/components/FreeChatTab.test.tsx`.

| ID | Exercises | Expected observable outcome |
|---|---|---|
| T-4.1 | Render `App` with both tabs available | A `tablist` with "Game Table" and "Free Chat" tabs exists; exactly one tab panel is visible at a time |
| T-4.2 | Messages where some have `meta.kind === "admin"` and some `"narrative"` | The Free Chat tab's `NarrativeLog` shows only admin-kind messages (via existing `isAdmin`); the Game Table tab is unaffected |
| T-4.3 | Typing and submitting from the Free Chat tab's `Composer` | The existing `sendUserMessage`/`POST /messages` call path is invoked unchanged (same function reference/props as Game Table's composer, not a new client) |
| T-4.4 | Switching tabs and back | Scroll position and draft text in each tab persist independently; no socket reconnect occurs |

### WP-5

All tests in `frontend/src/components/PlayerTurnPanel.test.tsx`.

| ID | Exercises | Expected observable outcome |
|---|---|---|
| T-5.1 | Selecting "Dialogue" in the panel and typing text, then submitting | A `POST /sessions/{id}/turn` body with `kind:"dialogue"` and no `action` is sent |
| T-5.2 | Selecting "Action" and choosing `roll` or `attack` with its args | A body with `kind:"action"` and the chosen `action` is sent; dialogue field is disabled/absent |
| T-5.3 | Selecting "Combination" with both dialogue and an action filled in | A body with `kind:"combination"` carrying both is sent |
| T-5.4 | Successful response with narration and (optionally) `advanced: true` | The panel renders action outcome then narration in sequence, and a visible "turn advanced" state before re-enabling |
| T-5.5 | A `400`/`404` error response | The panel surfaces the server's `detail` message and leaves the declaration editable, matching `App.tsx`'s error-surfacing conventions |
| T-5.6 | Panel mounted stand-alone in the Game Table tab | It renders inside the existing `#game-table` panel without altering `CombatTracker`/`SceneBar` markup or props (PAT-ARCH-016 zones preserved) |

## 3. Work Packages

### WP-1: Turn declaration shape validation (pure)

- **Files:** `app/schemas/turn.py` (new), `tests/test_turn_workflow_classification.py` (new).
- **Inputs:** `app/schemas/mutations.py`'s pydantic v2 `ConfigDict(extra="forbid")` convention;
  `app/services/messages.py`'s `MAX_INPUT_CHARS = 4096`.
- **Outputs:** a `TurnDeclarationReq` pydantic model: `kind: Literal["action","dialogue","combination"]`,
  `dialogue_text: str | None` (max 4096 chars, stripped), `action: TurnActionReq | None`
  (`tool: Literal["roll","attack"]`, `args: str` max 200 chars, `target_id: str | None`). A
  `model_validator(mode="after")` enforces: `action` kind requires `action`, forbids `dialogue_text`;
  `dialogue` kind requires `dialogue_text`, forbids `action`; `combination` requires both; raises
  `ValueError` naming the mismatched field (a `ValidationError` to pydantic callers). This package
  adds only the schema and its tests (against the model directly, not an endpoint);
  `TurnWorkflowError` lives in WP-2's service module, not here.
- **Acceptance criteria:** tests pass. The model imports no `app.deps`, store, or transport code.
- **Patterns used/created:** none (PAT-ARCH-005 envelope conventions apply once wired in WP-3).

### WP-2: `TurnWorkflowService` dispatch and message persistence

- **Files:** `app/services/turn_workflow_service.py` (new), `tests/test_turn_workflow_service.py` (new).
- **Inputs:** WP-1's `TurnDeclarationReq`; `ToolService.invoke(name, args, context)`
  (`app/services/tool_service.py`, returns `{"text", "meta"}` or raises `UnknownToolError`/`ToolError`;
  `attack.py`/`roll.py` commit their own mutations/rng; `narrate.py`'s `run()` calls
  `inference.generate` synchronously, no persistence); `EncounterService.advance(session_id)`
  (raises `EncounterError(400, ...)` with no active encounter); `store.create_message(session_id,
  message_id, payload, status="completed")` (`app/services/repos.py`); `MessageKind.NARRATIVE`/`ADMIN`
  (`app/type_defs.py`); `world_mining.mine_reply(world_store, *, session_id, reply_id, text,
  stoplist=...)` (PAT-ARCH-012, already used for `/narrate` replies).
- **Outputs:** a `TurnWorkflowError(ValueError)` class and a `TurnWorkflowService` constructed with
  `tool_service`, `store`, `encounter_service`, and optionally `world_store`/`mention_stoplist`.
  `execute(session_id, declaration, *, advance=False) -> dict`: (1) re-validates the declaration
  defensively, re-raising pydantic errors as `TurnWorkflowError`; (2) if `declaration.action` is
  set, calls `tool_service.invoke(action.tool, action.args, context={"session_id", "target_id"})`,
  catching `ToolError`/`UnknownToolError` and re-raising as `TurnWorkflowError`; (3) composes a
  narration input from `dialogue_text` (if any) and the action tool's `text` (if any), then calls
  `tool_service.invoke("narrate", composed_text, context={"session_id": session_id})`;
  (4) persists the declaration (`role="user"`, `meta.kind="narrative"`) then the narration
  (`role="assistant"`, `meta.kind="narrative"`, `meta.reply_to` the declaration id), in that order,
  only after both tool calls succeed (no partial writes on error, T-2.7); (5) if `advance` is True,
  calls `encounter_service.advance(session_id)`, catching `EncounterError` and setting
  `advanced: False` instead of raising; (6) if `world_store` was supplied, calls `mine_reply` for
  the narration reply, swallowing any exception (fail-soft, PAT-ARCH-012). Returns
  `{"action_result", "narration", "advanced", "encounter", "declaration_message_id",
  "reply_message_id"}`.
- **Acceptance criteria:** tests pass. Dispatch order is action (if
  any) before narration before advance; on any action/narration error, no message is written and
  `encounter_service.advance` is not called. The service imports no `sqlite3`, HTTP client, or
  `app.deps` (service-locator wiring happens in WP-3, not here).
- **Patterns used/created:** applies PAT-ARCH-020 (proposed), PAT-ARCH-004 (tool contract reuse),
  PAT-ARCH-012 (fail-soft mining), PAT-ARCH-013 (`meta.kind`). No pattern created.

### WP-3: Opening narration grounding and the `/turn` API route

- **Files:** `app/services/opening_narration.py` (new), `app/api/v1/turn.py` (new),
  `app/deps.py`, `app/services/build_services.py`, `app/api/v1/__init__.py`,
  `app/schemas/turn.py` (extend with response models), `tests/test_opening_narration.py` (new),
  `tests/test_turn_api.py` (new).
- **Inputs:** WP-1's `TurnDeclarationReq`; WP-2's `TurnWorkflowService`/`TurnWorkflowError`;
  `app/intelligence/prompt_builders.py`'s `select_world_entities(entities, texts, budget_chars)`,
  `build_world_section(selected)`, `build_narrator_prompt(adjudicator_output, params,
  player_intent=None)` (already used by `narrate.py`); `build_services.py`'s existing
  `reference`/`world_store`/`inference` construction and `world_mining.catalog_stoplist`;
  `app/deps.py`'s `get_<name>_service()` pattern; `app/api/v1/encounter.py`'s `APIRouter` +
  503-if-missing pattern; `app/api/v1/session.py`'s `require_local_token` use and `{"detail": ...}`
  envelopes (PAT-ARCH-005).
- **Outputs:** `build_opening_narration_prompt(character: dict, world_entities: list[dict],
  budget_chars: int = 800) -> str` in `opening_narration.py`: builds query texts from the
  character's `name`/`species`/`lineage` fields, selects canon entities via `select_world_entities`,
  renders `build_world_section`, and returns a prompt from `build_narrator_prompt` with that world
  section folded into `adjudicator_output` (e.g. `f"{world_section}\nThe adventure begins for
  {character.get('name', 'the hero')}."`) and `player_intent=None`. `app/api/v1/turn.py` adds
  `router = APIRouter(prefix="/api/v1/sessions/{session_id}", tags=["turn"],
  dependencies=[Depends(require_local_token)])` with idempotent `POST /opening` and `POST /turn`.
  `/opening` 404s for an unknown session, returns the stored opening when one already exists,
  otherwise calls `build_opening_narration_prompt` + `inference.generate`, and persists the result
  as the first assistant message (`meta.kind="narrative"`, no `reply_to`). The frontend requests
  this route immediately after creating/restoring a fresh session, so the player sees the starting
  scene before declaring a turn. `/turn` accepts `TurnDeclarationReq` plus optional
  `advance: bool = False`, returns a `TurnResultResp` mirroring WP-2's `execute()` dict, and maps
  `TurnWorkflowError` to `HTTPException(400, detail=str(exc))`. Both routes use the injected
  public inference service interface; neither reaches into a model client.
  `app/deps.py` gains `get_turn_workflow_service()`; `build_services.py` constructs one
  `TurnWorkflowService(tool_service, session_store, encounter_service, world_store,
  mention_stoplist)` under a `"turn"` key; `app/api/v1/__init__.py`/app wiring register the router
  (same place `mutations`/`encounter` routers are registered).
- **Acceptance criteria:** tests pass, plus the existing `tests/test_openapi.py`
  drift test. The routes follow PAT-ARCH-005 (`response_model`, `{"detail": ...}` errors,
  `require_local_token`). Opening narration is produced at most once per session and is
  idempotently reusable; turn submission never creates an opening scene implicitly.
- **Patterns used/created:** applies PAT-ARCH-005, PAT-ARCH-003 (prompt builders, no I/O inside),
  PAT-ARCH-020. No pattern created.

### WP-4: Free-chat tab reusing the existing chat pipeline unchanged

- **Files:** `frontend/src/App.tsx`, `frontend/src/components/FreeChatTab.tsx` (new),
  `frontend/src/components/FreeChatTab.test.tsx` (new), `frontend/src/index.css`.
- **Inputs:** `App.tsx` owns `messages`, `entities`, `draft`, `isSending`, `narrativeOnly`, and the
  `sendUserMessage`/composer callbacks wired to `NarrativeLog`/`Composer`; `frontend/src/lib/kind.ts`
  exports `isAdmin(message)` reading `message.meta?.kind === "admin"` (PAT-ARCH-013). `NarrativeLog`
  and `Composer` are reused as-is. No backend change is needed or permitted.
- **Outputs:** tests T-4.1-T-4.4 written first. A `FreeChatTab` rendering `NarrativeLog` filtered to
  `messages.filter(isAdmin)` and a `Composer` wired to the same send-message callback `App` already
  passes to the Game Table's composer (same function, not a copy). `App.tsx` gains a simple tab
  switcher (`'table' | 'chat'`) around the existing `#game-table` panel and the new `FreeChatTab`,
  each tab keeping its own local UI state (scroll, draft), not new global state.
- **Acceptance criteria:** tests pass and `npm run build` exits 0. Exactly one
  tab is visible at a time via an accessible `tablist`/`tab`/`tabpanel` structure. The Free Chat tab
  never calls a different send function, socket, or REST path; switching tabs does not reconnect
  the WebSocket or refetch messages. PAT-ARCH-016's three Game Table zones are unchanged.
- **Patterns used/created:** applies PAT-ARCH-016 (zones preserved) and reuses the ADR-0017
  side-chat pipeline verbatim per PAT-ARCH-020. No pattern created.

### WP-5: Player-turn workflow panel in the Game Table tab

- **Files:** `frontend/src/components/PlayerTurnPanel.tsx` (new),
  `frontend/src/components/PlayerTurnPanel.test.tsx` (new), `frontend/src/App.tsx`,
  `frontend/src/lib/api.ts`, `frontend/src/index.css`.
- **Inputs:** WP-3's `POST /api/v1/sessions/{session_id}/turn` accepting `{kind, dialogue_text?,
  action?: {tool, args, target_id?}, advance?}`, returning `{action_result, narration, advanced,
  encounter, opening_narration?}` (404/400 with `{"detail": str}`, matching `frontend/src/lib/api.ts`
  routes). `App.tsx` owns `sessionId`, `character`/`activeCharacterId`, and error-surfacing
  conventions (`errorText`) this panel should reuse; `combatActive`/`combatRequested` state tracks
  whether an encounter is active, for the `advance` option.
- **Outputs:** tests T-5.1-T-5.6 written first. A `PlayerTurnPanel`: a kind selector
  (`action`/`dialogue`/`combination`), a dialogue textarea (for `dialogue`/`combination`), an
  action sub-form (`roll`/`attack` choice, args, optional target, for `action`/`combination`),
  and a submit control calling a new `postTurn(sessionId, body)` in `api.ts` mirroring existing
  fetch helpers. On success it renders the action outcome, then the narration, in order, with an
  "advanced" indicator when `advanced: true`. On error it surfaces `detail` inline, editable. The
  panel mounts inside the existing `#game-table` panel without altering `CombatTracker`/`SceneBar`.
- **Acceptance criteria:** tests pass and `npm run build` exits 0. The panel
  sends exactly the body shape implied by the selected kind. It performs no polling and no direct
  WebSocket use; it calls only the new `postTurn` helper. Submitting is disabled while a request
  is in flight (own local state is acceptable; no change to the global `isSending` is required).
- **Patterns used/created:** applies PAT-ARCH-005 (error envelope) and PAT-ARCH-016 (zone
  preserved). No pattern created.

## 4. Other Details (at most ten lines)

- **Risks:** a new orchestration seam could grow into a second dispatcher if scope creeps; WP-2's
  acceptance criteria pin it to calling only existing tools/services with no new mechanics.
- **Rollback plan:** each backend WP is additive (new files, small wiring edits in `deps.py`/
  `build_services.py`/`__init__.py`); reverting WP-3's wiring and deleting new files removes the
  feature with no migration. Frontend WPs are additive; reverting `App.tsx`'s tab/panel wiring
  restores the single-panel layout.
- **Patterns applied/created:** PAT-ARCH-020 (proposed, applied; not accepted by this spec),
  PAT-ARCH-003/004/005/012/013/016 applied as accepted. No new pattern created.
- **Non-goals:** NLP-based intent classification, new dice/attack/damage mechanics, a new LLM
  entry point outside `inference.generate`, changing `EncounterService`/`GameMutationService`
  internals, and any change to the free-chat message pipeline itself.
