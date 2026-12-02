---
id: SPEC-0029
requirement: REQ-0007
adr: ADR-0024
status: draft
date: 2026-12-02
---

# Real, cancellable Ollama streaming across REST and WebSocket

## 1. Requirement

[REQ-0007](../requirements/LOG.md#req-0007); [ADR-0024](../adr/0024-unified-cancellable-ollama-streaming.md) remains proposed.

- The existing FIFO worker and store remain the sole inference producer and reply writer.
- REST SSE and WebSocket are thin adapters over one service-owned ordered event stream.
- A per-message cancellation signal may stop queued work or close a running Ollama stream.
- Inference health is a real, bounded Ollama `/api/tags` probe; configuration is not health.
- `PAT-ARCH-015` remains proposed and is the design basis, not an accepted invariant.

## 2. Test Spec

Run each package's focused tests while iterating, with no Ollama process or network. Test
fakes MUST exercise streamed NDJSON boundaries, blocked iterators, cancellation, and probe
failures. Run `npm run build`, the focused pytest files, and `scripts/gate.sh` before done.

### WP-1

| ID | Exercise | Expected outcome | Target |
|---|---|---|---|
| T-01 | Chunked `/api/chat` NDJSON | `chat_stream` yields non-empty text in order, including split JSON lines, and stops on `done`; payload uses `stream: true` | `tests/test_ollama_streaming.py` |
| T-02 | Closing or failing an active response iterator | The upstream response closes and malformed/transport failures become `IntelligenceError` without a partial return value | `tests/test_ollama_streaming.py` |
| T-03 | `/api/tags` health probe | Probe reports whether the configured model is listed; timeout, bad payload, missing model, and unreachable service are unhealthy | `tests/test_ollama_streaming.py` |
| T-04 | Existing one-shot client behavior | `chat`/`generate` remain non-streaming and existing tests remain green | `tests/test_ollama_client.py` |

### WP-2

| ID | Exercise | Expected outcome | Target |
|---|---|---|---|
| T-05 | Worker chat stream | Ordered `token` events reach subscribers; only the final joined assistant text is persisted; then exactly one `done` with message and reply ids is emitted | `tests/test_inference_streaming.py` |
| T-06 | Queued cancellation | Cancelled work never enters Ollama, emits one `cancelled` event, and stores user status `cancelled` | `tests/test_inference_streaming.py` |
| T-07 | Running cancellation | A blocked/next-chunk stream stops, its response closes, no assistant reply is persisted, and one `cancelled` event is terminal | `tests/test_inference_streaming.py` |
| T-08 | Stream failure | `error` is terminal, user error metadata is persisted, lock and worker survive for a later job, and no `done` follows | `tests/test_inference_streaming.py` |
| T-09 | Subscriber and terminal ordering | Multiple subscribers receive the same ordered events from one producer; after terminal, no further events are emitted | `tests/test_inference_streaming.py` |

### WP-3

| ID | Exercise | Expected outcome | Target |
|---|---|---|---|
| T-10 | REST SSE stream for an accepted message | `GET /api/v1/sessions/{session_id}/messages/{message_id}/stream` returns `text/event-stream` and forwards the service event order with one terminal event | `tests/test_rest_streaming.py` |
| T-11 | REST cancel adapter | `POST .../{message_id}/cancel` validates the session/message and delegates to the service; queued and running jobs surface `cancelled` over SSE and cannot become completed | `tests/test_rest_streaming.py` |
| T-12 | SSE disconnect, late terminal, and invalid ids | Disconnect does not stop the worker; an already-terminal job yields its durable terminal result; unknown session/message returns the documented 404 shape | `tests/test_rest_streaming.py` |

### WP-4

| ID | Exercise | Expected outcome | Target |
|---|---|---|---|
| T-13 | WebSocket token forwarding | A `user_message` yields `entry`, zero or more `token`, then persisted assistant `entry` and `done`; token `message_id` identifies the source user message | `tests/test_ws_session.py` |
| T-14 | WebSocket cancellation during streaming | A `{"action":"cancel","message_id":...}` frame is accepted while tokens flow, the stream emits one `cancelled`, and the socket remains usable for status | `tests/test_ws_session.py` |
| T-15 | WebSocket terminal failures | Stream failure emits `error`; cancelled jobs emit `cancelled`, not an error-shaped cancellation; a client disconnect cancels no background job | `tests/test_ws_session.py` |
| T-16 | Contract traceability | `docs/api/websocket.md` documents actions and the complete `snapshot`/`entry`/`token`/`done`/`cancelled`/`error`/`status` event union, including required fields and terminal guarantees | `tests/test_ws_session.py` |

### WP-5

| ID | Exercise | Expected outcome | Target |
|---|---|---|---|
| T-17 | Intelligence status probe | The status route invokes `inference.probe_health` and `model_loaded` reflects the probe result, never a configured capability or hard-coded flag | `tests/test_inference_health.py` |
| T-18 | Probe failure semantics | Unreachable/malformed tags and configured-model absence return an unhealthy 200 status unless the inference service itself is unavailable; queue fields remain valid | `tests/test_inference_health.py` |
| T-19 | Probe blocking boundary | A status request waits only for the bounded client probe and never enters the model lock or event-loop-blocking inference call | `tests/test_inference_health.py` |

### WP-6

| ID | Exercise | Expected outcome | Target |
|---|---|---|---|
| T-20 | Frontend token accumulation | Tokens append once to provisional content keyed by source `message_id`; events for another id cannot be combined | `tests/test_frontend_streaming.py` |
| T-21 | Terminal reconciliation | `done` replaces provisional content with the persisted assistant `entry`; `cancelled`/`error` clear only the matching provisional state and re-enable sending | `tests/test_frontend_streaming.py` |
| T-22 | Health and transport separation | Frontend model badge is changed only by the probed `/intel/status` result; WebSocket open/close and session `streaming` capability do not imply Ollama health | `tests/test_frontend_streaming.py` |
| T-23 | Frontend contract compilation | New event/action types and token reducer compile in the production TypeScript build | `frontend/src/types.ts`, `frontend/src/lib/streaming.ts` |

## 3. Work Packages

### WP-1: Add real Ollama streaming and probe primitives

- **Files:** `app/intelligence/client.py`, `tests/test_ollama_streaming.py`,
  `tests/test_ollama_client.py`
- **Inputs:** Existing `httpx`, the existing `/api/chat` one-shot contract, configured base
  URL/model/timeout, and `IntelligenceError`.
- **Outputs:** A synchronous Ollama NDJSON chat iterator and a bounded tags probe, both
  owned by `OllamaClient`; the iterator exposes close semantics and the probe identifies
  configured-model availability. Keep one-shot `chat`/`generate` behavior.
- **Acceptance criteria:** Satisfy WP-1's Test Spec. The stream request MUST use
  `stream: true`, MUST yield decoded content only, MUST close its response on cancellation
  or completion, and MUST convert transport, status, NDJSON, and response-shape failures
  to `IntelligenceError`. The probe MUST be non-mutating and MUST return unhealthy for
  timeout, invalid tags, absence of the configured model, or unreachable Ollama.
- **Patterns used/created:** proposed PAT-ARCH-015; PAT-ARCH-003, PAT-ARCH-004.

### WP-2: Implement the worker-owned event stream and cancellation

- **Files:** `app/services/inference_service.py`, `app/type_defs.py`,
  `tests/test_inference_streaming.py`, and only compatibility updates needed in
  `tests/test_inference_reply.py`, `tests/test_slash_dispatch.py`,
  `tests/session_helpers.py`
- **Inputs:** The WP-1 `OllamaClient` stream/probe API, the FIFO worker, prompt builders,
  tool dispatch, store APIs, `_ollama_lock`, and existing cancellation call.
- **Outputs:** Typed per-message `token`/`done`/`cancelled`/`error` events; a thread-safe
  subscription channel; worker-driven stream iteration, final persistence, and one
  terminal event; a cancellation signal checked for queued and running jobs.
- **Acceptance criteria:** Satisfy WP-2's Test Spec. The worker MUST be the only event
  producer and final reply writer; each job emits at most one terminal event in order.
  `token` data is provisional and never written per token. Running cancellation MUST
  close Ollama at the next safe chunk boundary; queued cancellation MUST not call Ollama.
  Slash/tool jobs that do not use chat remain one-shot but use the same terminal channel.
  The service lock spans one chat stream and is released on success, error, or cancel;
  `done` includes the durable assistant `reply_id`. Existing prompt, tool, correction,
  mining, queue, and single-generation behavior MUST remain intact.
- **Patterns used/created:** proposed PAT-ARCH-015; PAT-ARCH-001, PAT-ARCH-003,
  PAT-ARCH-004, PAT-ARCH-012.

### WP-3: Add REST SSE and cancellation adapters

- **Files:** `app/api/v1/session.py`, `tests/test_rest_streaming.py`, and any narrowly
  scoped response/event typing added to `app/schemas/v1.py`
- **Inputs:** Existing authenticated message creation/status routes; a WP-2
  `OllamaInferenceService` subscription API; authoritative session-store reads.
- **Outputs:** Authenticated SSE
  `GET /api/v1/sessions/{session_id}/messages/{message_id}/stream` and cancellation
  `POST /api/v1/sessions/{session_id}/messages/{message_id}/cancel`, with explicit
  response and error behavior.
- **Acceptance criteria:** Satisfy WP-3's Test Spec. The SSE adapter MUST only frame and
  forward WP-2 events as SSE; it MUST not call Ollama, build prompts, write replies, or
  invent tokens. It MUST terminate after one terminal event. If attached after completion,
  it MUST emit a durable terminal result without replaying tokens. Disconnect closes the
  local subscription, not the worker. Cancel returns success when the service records a
  cancellation request and 404 for unknown session/message; invalid state may be reported
  as a typed non-success without producing a second terminal event. Retain existing
  message POST and polling behavior.
- **Patterns used/created:** proposed PAT-ARCH-015; PAT-ARCH-001, PAT-ARCH-005.

### WP-4: Stream and cancel through the WebSocket adapter and document it

- **Files:** `app/api/v1/ws.py`, `tests/test_ws_session.py`,
  `docs/api/websocket.md`
- **Inputs:** The existing single session WebSocket, message helpers, the
  WP-2 service subscription/cancel APIs, and existing snapshot/entry/status semantics.
- **Outputs:** Concurrent receive and event-forwarding so `token`, terminal, and `cancel`
  are not blocked by one another; canonical WebSocket event serialization; a new checked-in
  WebSocket contract document.
- **Acceptance criteria:** Satisfy WP-4's Test Spec. A successful chat emits `entry` for
  the user, zero or more `{type:"token", message_id, content}` events, persisted
  assistant `entry`, then one `done`. `cancelled` and `error` each identify
  `message_id` and are terminal. `cancel` is accepted by action while an event stream is
  active; unknown/bad cancellation requests yield an `error` but do not close the
  socket. Client disconnect MUST stop only that adapter's subscription, and every
  pre-existing snapshot, idempotency, regeneration, queue, and status behavior MUST
  remain. The document MUST distinguish client actions from server events and state
  ordering, terminality, and no-replay behavior.
- **Patterns used/created:** proposed PAT-ARCH-015; PAT-ARCH-001, PAT-ARCH-005.

### WP-5: Replace configured health with a probed service result

- **Files:** `app/services/inference_service.py`, `app/api/v1/intelligence.py`,
  `app/schemas/v1.py`, `tests/test_inference_health.py`
- **Inputs:** The WP-1 client probe, existing inference dependency and status response,
  and configured-model metadata.
- **Outputs:** Service-owned `probe_health` returning model-availability state and an
  `/api/v1/intel/status` response derived from it.
- **Acceptance criteria:** Satisfy WP-5's Test Spec. The route MUST never read the
  configuration object to infer `model_loaded`, MUST not derive health from session
  `streaming` capability, and MUST perform no prompt generation or queue mutation.
  The probe uses the existing bounded timeout and must not block the asyncio event loop.
  Missing `inference` remains 503; a completed unhealthy probe remains a valid 200 with
  `model_loaded: false` and unchanged queue metadata.
- **Patterns used/created:** proposed PAT-ARCH-015; PAT-ARCH-004, PAT-ARCH-005.

### WP-6: Accumulate frontend tokens and consume probed health separately

- **Files:** `frontend/src/types.ts`, `frontend/src/lib/ws.ts`,
  `frontend/src/lib/streaming.ts`, `frontend/src/App.tsx`,
  `frontend/src/components/SceneBar.tsx`,
  `tests/test_frontend_streaming.py`
- **Inputs:** The WP-4 documented WebSocket action/event contract and the WP-5 status
  response contract; current React message list and socket lifecycle.
- **Outputs:** Typed token/cancelled events, a cancel action sender, message-id-keyed
  provisional token accumulation, terminal reconciliation, and model health presentation
  sourced only from `/intel/status`.
- **Acceptance criteria:** Satisfy WP-6's Test Spec. Tokens MUST append in arrival order
  to only the matching provisional assistant display and MUST not write to storage or
  alter the durable user message. The persisted assistant `entry` plus `done` replaces
  provisional text; cancellation/error removes or marks only the matching provisional
  state and restores composer readiness. Socket, queue, and session capability changes
  MUST NOT set model health. Existing snapshots, corrections, history ordering, world
  marks, and unrelated UI behavior MUST compile and remain unchanged. Production
  `npm run build` MUST pass.
- **Patterns used/created:** proposed PAT-ARCH-015; PAT-ARCH-005, PAT-ARCH-014.

## 4. Other Details

- **Risks:** Token streaming exposes ordering/cancellation races; enforce one terminal event and prove late/disconnected behavior.
- **Rollback plan:** Retain one-shot `chat`/`generate`, polling, and current routes; revert adapters/consumer while leaving old durable terminal reads available.
- **Patterns applied/created:** PAT-ARCH-001/003/004/005/012/014 applied; PAT-ARCH-015 remains proposed; none created.
- **Non-goals:** No alternate model providers, event replay, token persistence, remote auth redesign, model pulling/warming, or unrelated UI behavior changes.
