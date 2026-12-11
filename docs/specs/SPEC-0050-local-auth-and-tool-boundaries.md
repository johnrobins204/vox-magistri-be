---
id: SPEC-0050
requirement: REQ-0063
adr: ADR-0042
status: draft
date: 2026-12-11
---

# Local-development authentication and trusted tool boundaries

## 1. Requirement

[REQ-0063](../requirements/LOG.md#req-0063). Proposed ADR:
[ADR-0042](../adr/0042-local-auth-and-tool-boundaries.md).

- A local token is a development gate only: HTTP uses Bearer auth and browser
  WebSockets use a `token` query parameter, both validated against the configured
  `AuthSettings.local_dev_token`.
- Named HTTP/WS entry points reject invalid credentials before session or
  intelligence data is exposed; this does not add identity, authorization,
  sessions, rotation or production-hardening claims.
- Direct tool requests contain only typed, non-authoritative input. Session,
  store, service and actor authority comes from trusted server flow and actual
  encounter state, never request JSON.
- REQ-0063 completes only the authentication subset of backlog REQ-0009; CORS
  and broader browser-auth work stay with REQ-0009 and must be merged/re-scoped
  there rather than duplicated into a second backlog implementation.
- ADR-0042 and PAT-ARCH-027 are proposed. No production package begins until a
  human explicitly accepts that decision and the PAT-ARCH-004 clarification;
  implementation does not mutate accepted PAT-ARCH-004.

## 2. Test Spec

Run Python tests with in-memory SQLite and network-free tool/inference doubles.
Use `dev` (or an explicitly overridden configured token) for successful local
auth, and assert status/body/close code rather than only route invocation.
Frontend URL tests run under Vitest.

### WP-1

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-1.1 | Validate absent, malformed, wrong and exact Bearer values through `require_local_token` | Missing/malformed/wrong values return 401; only the configured `AuthSettings.local_dev_token` succeeds | `tests/test_local_auth_boundaries.py` |
| T-1.2 | Override the configured local token in a fresh settings state | The override, not the hard-coded `"dev"` default, controls the comparison | `tests/test_local_auth_boundaries.py` |
| T-1.3 | Call POST session, every intelligence route and snapshot without and with valid auth | Named routes return 401 before collaborator/data use when invalid and retain established successful behavior when valid | `tests/test_local_auth_boundaries.py` |
| T-1.4 | Connect to a known session with missing, wrong and valid WS query tokens | Invalid sockets close with 1008 before snapshot; valid token receives the normal snapshot | `tests/test_local_auth_boundaries.py`, `tests/test_ws_session.py` |
| T-1.5 | Re-run existing REST, intelligence and WS suites after adding credentials | Existing session/message/tool/stream behavior is unchanged except authentication; obsolete `test-token` fixtures are not accepted | affected suites named in WP-1 |

### WP-2

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-2.1 | Send `context`, including `session_id` and `actor_id`, to direct tool invoke | FastAPI rejects arbitrary/authoritative context (422) and no tool sees the JSON object | `tests/test_tool_calling.py` |
| T-2.2 | Invoke a recording tool with valid typed arguments | It receives only `args` plus normal trusted default/service context; no raw request context is forwarded | `tests/test_tool_calling.py` |
| T-2.3 | Dispatch an authoritative tool through worker/server flow | Server-derived `session_id`, store/message identity and encounter actor are used; a client cannot replace `session_id` or choose an actor outside the encounter | `tests/test_slash_dispatch.py`, `tests/test_tool_calling.py` |
| T-2.4 | Raise an unexpected exception from direct invoke while capturing logs | Response is a stable generic 500 without exception text; server logs retain the exception | `tests/test_tool_calling.py` |
| T-2.5 | Exercise unknown, input and inference tool errors | Existing 404, 400 and 502 observable contracts remain unchanged | `tests/test_tool_calling.py` |
| T-2.6 | Inspect live OpenAPI request contract | `ToolInvokeReq` exposes the typed request without `context`; session/intel HTTP operations remain represented as existing secured API operations | `tests/test_tool_calling.py`, `docs/api/openapi.json` |

### WP-3

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-3.1 | Build a session WebSocket URL with the configured API token | URL preserves base host/protocol and session path, and has one URL-encoded `token` query value equal to `VITE_API_TOKEN` | `frontend/src/lib/config.test.ts` |
| T-3.2 | Open the session socket through `openSessionSocket` | The `WebSocket` constructor receives the authenticated URL and the existing action/event behavior is unchanged | `frontend/src/lib/config.test.ts`, `frontend/src/lib/ws.ts` |
| T-3.3 | Inspect checked-in WS contract | Connection documentation states the `token` query parameter and policy-close 1008 behavior, and does not describe production authentication | `docs/api/websocket.md` |

## 3. Work Packages

### WP-1: Enforce configured local auth at all named transports
- **Code-writer:** Python Developer
- **Files:** `app/config.py` (read-only contract), `app/deps.py`,
  `app/api/v1/intelligence.py`, `app/api/v1/ws.py`, `app/api/v1/session.py`,
  `tests/test_local_auth_boundaries.py` (new), `tests/session_helpers.py`,
  `tests/test_app_factory.py`, `tests/test_campaign_notes_api.py`,
  `tests/test_campaign_setup_api.py`, `tests/test_encounter_api.py`,
  `tests/test_inference_health.py`, `tests/test_intel_snapshot.py`,
  `tests/test_message_kind.py`, `tests/test_prompt_pipeline.py`,
  `tests/test_session_character_api.py`, `tests/test_session_rest.py`,
  `tests/test_slash_dispatch.py`, `tests/test_tool_descriptions.py`,
  `tests/test_turn_api.py`, `tests/test_websocket.py`, `tests/test_world_api.py`,
  `tests/test_ws_session.py`.
- **Inputs:** `AuthSettings.local_dev_token` already exists; REQ-0063 names the
  local Bearer and browser query transports; ADR-0042 and PAT-ARCH-027 are
  proposed and must be human-accepted before production edits.
- **Outputs:** One configured-token validation rule used by
  `require_local_token`, protection on every route in `intelligence.py`, POST
  `/api/v1/sessions`, and pre-accept WS validation; targeted credential updates
  keep unrelated suites exercising their prior behavior.
- **Acceptance criteria:** T-1.1–T-1.5 pass. The HTTP comparison is
  constant-time; missing or wrong HTTP auth is 401. Missing or wrong WS auth
  closes 1008 before acceptance or snapshot. Valid auth retains status, body,
  session and event behavior. No CORS policy, user identity or production
  hardening is added.
- **Patterns used/created:** PAT-ARCH-001, PAT-ARCH-005 applied;
  PAT-ARCH-027 created as proposed and pending human approval; PAT-CODE-001.

### WP-2: Remove direct-tool authority and sanitize invoke failures
- **Code-writer:** Python Developer
- **Files:** `app/schemas/v1.py`, `app/api/v1/intelligence.py`,
  `app/services/tool_service.py` (read-only unless a narrowly scoped trust
  assertion requires documentation), `app/services/inference_service.py`
  (read-only server-dispatch contract), `app/intelligence/tools/attack.py`
  (read-only membership behavior), `tests/test_tool_calling.py`,
  `tests/test_slash_dispatch.py`, `docs/api/openapi.json`.
- **Inputs:** The direct HTTP route has valid local authentication available;
  worker dispatch already supplies store, `session_id`, message identity and
  inference context; encounter validation is the authoritative membership
  source. PAT-ARCH-004 is accepted, but its endpoint-context/error wording has
  a proposed ADR-0042 clarification requiring human approval.
- **Outputs:** A closed direct-invoke request shape with only typed
  non-authoritative fields; no forwarding of raw `ToolInvokeReq.context`;
  unchanged trusted worker authority; stable generic 500 invoke response; and
  synchronized OpenAPI.
- **Acceptance criteria:** T-2.1–T-2.6 pass. Raw context and spoofed
  `session_id`/`actor_id` cannot enter the direct tool path. Worker-derived
  authority and real encounter participant validation remain operational.
  Unknown 404, `ToolError` 400 and `IntelligenceError` 502 remain typed
  observable outcomes. Unexpected 500 bodies contain no exception value while
  the log retains traceback evidence. No tool gains a second reply writer and
  no accepted PAT-ARCH-004 file is edited.
- **Patterns used/created:** PAT-ARCH-001, PAT-ARCH-004 and PAT-ARCH-005
  applied; proposed PAT-ARCH-027 requires human approval before execution.

### WP-3: Send the local token on browser WebSockets
- **Code-writer:** React Developer
- **Files:** `frontend/src/lib/config.ts`, `frontend/src/lib/ws.ts`,
  `frontend/src/lib/config.test.ts` (new), `docs/api/websocket.md`.
- **Inputs:** The backend accepts the same configured local token through a
  `token` query parameter and closes invalid credentials with 1008;
  `VITE_API_TOKEN` already supplies the HTTP client token.
- **Outputs:** `toWebSocketUrl` emits one encoded token parameter; the existing
  socket helper uses that URL without changing its event/actions; documentation
  records connection authentication and its local-development limitation.
- **Acceptance criteria:** T-3.1–T-3.3 pass. URLs use ws/wss consistently with
  the API base, preserve the session path, do not duplicate the token, and do
  not add first-frame auth, subprotocol auth, user identity or production claims.
- **Patterns used/created:** PAT-ARCH-027 (proposed; human approval required);
  PAT-ARCH-005 and PAT-ARCH-015 applied.

## 4. Other Details (at most ten lines)
- **Risks:** WS query tokens may appear in local URL/proxy logs; auth test migration is broad but mechanical.
- **Rollback plan:** Revert each WP independently; remove the query parameter/route guards/request-shape change and restore tests, with no schema migration.
- **Patterns applied/created:** PAT-ARCH-001/004/005/015/CODE-001 applied; PAT-ARCH-027 proposed, not accepted; PAT-ARCH-004 is not edited.
- **Merge/re-scope:** REQ-0063 owns this local-token/tool-boundary slice; REQ-0009 retains residual CORS and broader auth ownership for a later backlog re-scope.
- **Non-goals:** OAuth, users/roles, cookies, token issuance/rotation, tenancy, CORS, rate limits, TLS, production identity or production-hardening certification.
