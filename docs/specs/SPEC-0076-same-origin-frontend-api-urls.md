---
id: SPEC-0076
requirement: REQ-0085
adr: null
status: draft
date: 2026-12-13
---

# Same-origin frontend API and WebSocket URLs (spec-lite)

## 1. Requirement

[REQ-0085](../requirements/LOG.md#req-0085). ADR: none.

- Default HTTP URLs are same-origin paths beginning `/api`; an unset or blank
  `VITE_API_BASE_URL` does not insert the backend host.
- Default WebSocket URLs use the current page origin with `ws:` for `http:` and
  `wss:` for `https:` while retaining the session route, token query, and
  required URL encoding.
- A nonblank `VITE_API_BASE_URL` remains the deployment override for HTTP and
  WebSocket origin/protocol selection.
- Vite development and preview servers both proxy `/api`, including WebSocket
  upgrades, so the relative defaults work in either server.
- Frontend configuration, tests, and documentation change only; no backend,
  API contract, or persisted-data behavior changes.

## 2. Test Spec

Add or update focused Vitest coverage first, run the relevant tests to observe
the old absolute-default failures, implement the configuration change, and rerun
`npm run test` and `npm run build` from `frontend/`. Tests must exercise the
public URL helpers and real API/socket call sites rather than duplicate their
URL-building logic.

### WP-1

| ID | What is exercised | Expected observable outcome | Target file |
|---|---|---|---|
| URL-01 | Resolve `getApiBaseUrl()` and representative HTTP helpers with `VITE_API_BASE_URL` unset and blank | The base resolves to the relative default and `fetch` receives `/api/...` URLs, never `http://127.0.0.1:5000/api/...` | `frontend/src/lib/config.test.ts`, `frontend/src/lib/api.test.ts` |
| URL-02 | Resolve the default WebSocket URL under HTTP and HTTPS page origins, including a session id and token requiring encoding | The URL is the page host's `ws:` or `wss:` same-origin `/api/v1/ws/sessions/...` URL with exactly one correctly encoded token parameter and no stale query | `frontend/src/lib/config.test.ts` |
| URL-03 | Open a session socket through the default and explicit URL configurations | `WebSocket` receives the expected URL; open/message/error behavior and all send actions remain unchanged | `frontend/src/lib/config.test.ts` |
| URL-04 | Resolve HTTP and WebSocket helpers with a nonblank explicit base URL for each supported HTTP/HTTPS/WS/WSS override | HTTP uses the configured base and WebSockets use its host and matching `ws:`/`wss:` protocol, `/api` route, encoded session id, and encoded token | `frontend/src/lib/api.test.ts`, `frontend/src/lib/config.test.ts` |
| URL-05 | Inspect the Vite server and preview proxy configuration | Both development and preview define `/api` with the local backend target and WebSocket proxying enabled | `frontend/vite.config.test.ts` |
| URL-06 | Run existing frontend URL assertions after the default changes | About and campaign API tests expect relative `/api` URLs by default and continue to verify method, headers, body, parsing, and error behavior | `frontend/src/components/AboutModel.test.tsx`, `frontend/src/lib/campaignApi.test.ts` |

## 3. Work Packages

### WP-1: Make frontend API URLs same-origin by default

- **Code-writer:** React Developer
- **Files:** `frontend/src/lib/config.ts`,
  `frontend/src/lib/config.test.ts`, `frontend/src/lib/api.test.ts`,
  `frontend/src/components/AboutModel.test.tsx`,
  `frontend/src/lib/campaignApi.test.ts`, `frontend/vite.config.ts`,
  `frontend/vite.config.test.ts` (new), `frontend/.env`,
  `frontend/.env.example`, `frontend/README.md`, `README.md`
- **Inputs:** `frontend/src/lib/api.ts` constructs HTTP routes as
  ``${getApiBaseUrl()}/api/...`` and `frontend/src/lib/ws.ts` passes
  `toWebSocketUrl(sessionId)` to `WebSocket`; both already preserve bearer-token
  and socket-action behavior. The backend API remains rooted at `/api/v1`, and
  Vite currently proxies `/api` with WebSockets only for the development
  server. The current frontend environment files explicitly set the localhost
  backend and existing tests assert that absolute default.
- **Outputs:** Change the API configuration default and URL derivation, add the
  URL-focused tests in URL-01 through URL-06, make the Vite preview server proxy
  `/api` equivalently to development, and make local environment/example and
  README guidance describe the same-origin default plus an optional explicit
  base URL override. Keep the token default and all request/socket payload
  contracts unchanged.
- **Acceptance criteria:** URL-01 through URL-06 pass. With the variable absent
  or whitespace-only, every HTTP helper emits a root-relative `/api/...` URL
  suitable for the current Vite origin. The default WebSocket helper resolves
  against the browser's current origin, maps HTTP to `ws:` and HTTPS to `wss:`,
  preserves the `/api/v1/ws/sessions/{encoded-session}` path, and replaces any
  previous query with exactly one encoded `token` value. Session socket
  construction and event/action behavior remain intact. With a nonblank
  `VITE_API_BASE_URL`, retain existing override semantics: HTTP URLs use the
  configured base, while WebSockets use its host and protocol mapping and
  still own the API route, session encoding, and token query. Configure
  equivalent `/api` proxy targets and WebSocket upgrades for Vite dev and
  preview; do not rely on CORS configuration or direct backend-origin requests.
  Remove or comment out the localhost base override in `frontend/.env` and
  `.env.example`, document how to opt into an explicit deployment base, and
  update root/frontend README examples without changing the default token.
  Do not edit `app/`, backend tests, API schemas/contracts, dependencies, or
  browser-storage behavior. Run the complete frontend test suite and build.
- **Patterns used/created:** [PAT-ARCH-005](../patterns/architecture/PAT-ARCH-005-http-api-contract.md)
  (unchanged API/WS route contract) and
  [PAT-ARCH-015](../patterns/architecture/PAT-ARCH-015-unified-ollama-streaming.md)
  (frontend remains a transport adapter); none created.

## 4. Other Details (at most ten lines)

- **Risks:** URL construction can accidentally create `//api`; test unset/blank and explicit values, and a preview proxy drift can hide production-preview behavior.
- **Rollback plan:** Restore `config.ts`, Vite proxy configuration, environment/README guidance, and focused test expectations; backend state and schema are unaffected.
- **Patterns applied/created:** PAT-ARCH-005 and PAT-ARCH-015 unchanged (accepted); no pattern changes or new patterns.
- **Non-goals:** Backend/CORS changes, API version/path redesign, authentication changes, deployment ingress, storage/data migration, dependency changes, or unrelated frontend behavior.
