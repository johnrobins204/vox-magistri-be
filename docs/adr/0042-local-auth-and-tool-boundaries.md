---
id: ADR-0042
status: proposed
date: 2026-12-11
requirement: REQ-0063
supersedes: null
superseded_by: null
---

# Local-development authentication and trusted tool boundaries

## Context

REQ-0063 closes the deferred authentication gap owned by REQ-0009, but narrows
it to the existing local-development token. `app/deps.py` currently checks only
the `Bearer ` prefix, although `AuthSettings.local_dev_token` already exists and
`settings.json` supplies `dev`. `app/api/v1/intelligence.py` and `ws.py` have no
authentication, and `POST /api/v1/sessions` is the only unprotected session
route. The frontend sends the configured token for HTTP, while browser
`WebSocket` cannot set an `Authorization` header.

The direct tool endpoint also forwards `ToolInvokeReq.context` as
`client_context`; although `ToolService` drops a protected-key list, the raw
object still crosses the trust boundary. Worker dispatch is different:
`inference_service.py` supplies `session_id` from the queued job, and
`attack.py` verifies target and actor membership in that encounter. Unexpected
tool exceptions are currently returned as their raw string by
`intelligence.py`.

Applicable patterns are PAT-ARCH-001, PAT-ARCH-004 and PAT-ARCH-005. This is a
cross-cutting HTTP/WebSocket authentication convention and has multiple viable
browser transports, so an ADR is required. It does not add users, roles,
sessions, token issuance or production-grade identity.

## Decision Drivers

| Dimension | Weight | Why it matters here |
|---|---:|---|
| Simplicity / smallest-edit fit | 3 | The standing charter favors a local correction over an auth subsystem. |
| Reversibility | 3 | Token transport and tool input shape are externally visible but easy to isolate. |
| Maintainability for one person | 3 | One validation helper and one server-owned context rule reduce route drift. |
| Reuse of existing patterns/dependencies | 2 | FastAPI dependencies, `AuthSettings`, Vite token config and stdlib utilities already exist. |
| Fun / learning value | 2 | A small FastAPI/WebSocket boundary is useful without framework work. |
| Performance / scalability | 1 | These checks affect only connection/request admission at local hobby scale. |
| Security beyond sane defaults | 1 | REQ-0063 explicitly excludes production hardening. |
| Browser compatibility | 3 | The existing React client uses native `WebSocket`, which cannot set arbitrary headers. |
| Trusted-boundary integrity | 3 | Session and actor authority currently depends on where tool context originates. |
| REQ-0009 overlap control | 2 | REQ-0063 closes a subset; CORS and broader auth behavior must remain separately owned. |

## Considered Options

1. Validate the configured token centrally; use HTTP Bearer auth and a browser
   WebSocket query token, derive all tool authority server-side, and sanitize
   unexpected tool errors.
2. Authenticate WebSockets with a required first auth frame before accepting any
   business event, with the same server-owned tool boundary.
3. Authenticate WebSockets with a token-bearing `Sec-WebSocket-Protocol`, with
   the same server-owned tool boundary.
4. Retain the status quo: prefix-only HTTP checks, unauthenticated listed routes,
   raw request context and unsanitized 500 strings.

## Rubric Scoring

Scores: 1 (poor) to 5 (strong). Totals multiply each score by the stated weight.

| Option | Simplicity | Reversibility | Maintainability | Reuse | Fun | Perf | Security | Browser | Boundary | Overlap | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1. Query-token WS + central guard | 5 — one existing dependency plus `ws.query_params` | 5 — transport-local, no token store | 4 — one rule covers all routes | 5 — FastAPI, existing settings and Vite token | 3 — bounded transport work | 4 — one header/query comparison | 3 — local shared secret only | 5 — native browser URL supports it | 5 — direct endpoint cannot supply authority | 4 — leaves deferred CORS separate | **103** |
| 2. First auth frame | 3 — adds protocol state and timeout path | 4 — confined to WS | 4 — explicit state machine | 4 — uses existing native WS frames | 3 — modest protocol learning | 3 — one extra frame | 4 — avoids URL token exposure | 5 — native WS JSON remains usable | 5 — same server ownership | 4 — leaves REQ-0009 remainder | **93** |
| 3. WebSocket subprotocol | 2 — custom handshake negotiation in two layers | 4 — handshake-local | 3 — token encoded in protocol metadata | 2 — no existing protocol convention | 4 — handshake learning | 4 — no extra frame | 4 — avoids URL token | 4 — browsers support it, but API is less direct | 5 — same server ownership | 2 — broadens protocol convention beyond REQ-0063 | **78** |
| 4. Status quo | 5 — no edit | 5 — no rollback | 1 — route and trust rules remain inconsistent | 5 — no dependency | 1 — closes no gap | 5 — unchanged | 1 — accepts every token | 1 — missing WS auth is not a convention | 1 — raw authority remains possible | 1 — does not close the stated REQ-0009 subset | **59** |

## Decision Outcome

Choose option 1. HTTP uses the existing Bearer dependency, which validates with
the configured `AuthSettings.local_dev_token` (including a constant-time
comparison). The intelligence router, WebSocket handler and session-creation
route all invoke that local guard. The React socket supplies the same
`VITE_API_TOKEN` as a `token` query parameter; failure closes with policy code
1008 before a snapshot is sent.

The direct tool endpoint passes only `args` (or other explicitly typed,
non-authoritative fields). It does not accept or forward arbitrary
`ToolInvokeReq.context`. Server dispatch continues to obtain `session_id`,
store and message identity from the queued job. `actor_id` is likewise
server-derived from that session's encounter; tool/service validation against
the actual participant set remains the final check. An unexpected invoke
exception is logged server-side and returned as a stable generic 500 message,
without exception text.

This trades URL-level token visibility for the smallest browser-native
WebSocket edit. The token is explicitly only a local shared-development gate:
no authorization model, per-user identity, OAuth, rotation, cookie session,
multi-tenancy, CORS policy or production security claim is introduced. CORS
remains part of REQ-0009 rather than being silently absorbed here.

## Consequences

- Positive: every named HTTP/WS entry point follows one configured-token rule.
- Positive: direct callers cannot manufacture session or actor authority through
  JSON context, while trusted worker dispatch remains unchanged.
- Positive: internal exception details remain in logs rather than API output.
- Negative: browser WebSocket URLs contain the local token and may appear in
  local proxy/access logs.
- Negative: many existing unauthenticated tests and frontend WS URLs require
  narrowly targeted updates.
- Follow-up: keep REQ-0009's residual CORS and broader browser-auth work explicit;
  do not reinterpret this ADR as a production authentication design.

## Pattern Impact

PAT-ARCH-001 remains unchanged: transports stay thin adapters over the one store.
PAT-ARCH-004 is the governing tool boundary but its accepted text currently says
client context may add non-protected keys and that arbitrary 500 messages are
returned. REQ-0063 intentionally replaces those endpoint-specific rules with no
raw request context and a generic 500 message. That accepted pattern must be
revised only after human sign-off; the architect does not mutate it here.
PAT-ARCH-005 remains in use for model/error-shape updates and checked-in OpenAPI.
