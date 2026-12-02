---
id: ADR-0024
status: proposed
date: 2026-12-02
requirement: REQ-0007
supersedes: null
superseded_by: null
---

# One cancellable streaming pipeline for REST and WebSocket inference

## Context

REQ-0007 requires token streaming, mid-stream cancellation, and probed inference health.
Today `OllamaClient.chat` sets `stream: false`; `generate_tokens` waits for the full
reply in a thread and yields it once (`app/intelligence/client.py`,
`app/services/inference_service.py:536`). REST and WebSocket both enqueue correctly, but
WebSocket only polls the terminal store row (`app/api/v1/ws.py:154-183`). `cancel` affects
queued jobs only, `model_loaded` is hard-coded true, and the frontend has no token event.
The session store and FIFO worker remain the sole reply-write path (PAT-ARCH-001/003).

**ADR triggers:** this establishes a cross-transport/backend event contract and has
several viable implementations; it also requires a sign-off on accepted PAT-ARCH-003/004
wording about the streaming entry point.

## Decision Drivers

Scores: 1 poor to 5 strong; weighted total is `sum(score × weight)`, maximum 105.

| Dimension | Weight | Why |
|---|---:|---|
| Simplicity / smallest edit | 3 | Constraints favor a small hobby-project change. |
| Reversibility | 3 | The event contract will be consumed by the browser. |
| One-person maintainability | 3 | Two streaming paths would be costly to debug. |
| Existing patterns/dependencies | 2 | Reuse the worker, store, threading and httpx. |
| Fun / learning | 2 | Streaming and cancellation are useful learning. |
| Performance / scalability | 1 | Local single-user latency matters; scale does not. |
| Extra security hardening | 1 | Sane defaults only, per constraints. |
| Requirement completeness | 3 | Token, done, error and cancel must be real, not cosmetic. |
| Contract consistency | 3 | REST, WebSocket and frontend must agree on event meaning. |

## Considered Options

| Option | Simp | Rev | Maint | Reuse | Fun | Perf | Sec | Complete | Contract | Total |
|---|---|---|---|---|---|---|---|---|---|---:|
| **A. Worker-owned stream plus per-job event subscriptions** | 3: service/client, two adapters and tests | 4: one internal event shape can evolve with docs | 5: one producer, one cancellation state | 5: keeps current FIFO worker/store/httpx | 4: real NDJSON and cancellation | 4: token latency improves without extra model calls | 3: no new exposed trust layer | 5: covers stream, cancel, and SSE/WS consumers | 5: both adapters serialize the same event source | **91** |
| B. REST SSE and WS each stream Ollama directly under the service lock | 4: removes worker handoff, but duplicates prompts/reply handling | 3: transport coupling is removable but hard to spot | 2: two producers can drift | 2: bypasses existing queued worker convention | 3: simple transport work | 4: low forwarding overhead | 3: no new dependency | 1: cannot satisfy one implementation/one FIFO path; **disqualified** | 2: duplicated serializers have separate failure modes | **53** |
| C. Worker writes each partial token to SQLite; transports poll for deltas | 3: one existing store but no small delta API exists | 4: storage remains authoritative | 4: one producer, though readers synthesize events | 5: uses PAT-ARCH-001/002 directly | 2: mostly polling | 2: one write per token and read polling | 3: no new boundary | 3: real tokens, but cancellation/delivery remain adapter logic | 4: same persisted text, but event ordering is inferred | **73** |
| D. Status quo | 5: no edit | 5: no new contract | 2: known false single-token stream stays misleading | 4: uses current service | 1: no new behavior | 3: one response remains low overhead | 3: unchanged | 1: fails every streaming MUST; **disqualified** | 1: no token or cancel contract | **58** |

All rows were checked against the actual client, worker, WS handler, status route and
frontend event union. No new dependency is needed.

## Decision Outcome

Choose **Option A (91/105)**.

1. `OllamaClient` gets one synchronous NDJSON `/api/chat` iterator and one real
   `/api/tags` probe. The inference service remains the sole production owner of that
   client. The iterator runs in the existing worker thread, so FastAPI's event loop never
   blocks.
2. The worker builds prompts and processes Ollama jobs as today, but publishes typed
   `token`, `done`, `error`, and `cancelled` events to a thread-safe per-message
   subscription channel. The worker alone persists the final assistant row and terminal
   status; adapters never write streaming text.
3. REST adds an SSE subscription for an accepted message; WebSocket subscribes to the same
   channel. A queued event may precede tokens. Exactly one terminal event ends each
   subscription.
4. `cancel(message_id)` sets a thread-safe cancellation signal and the stream loop checks it
   between chunks, closes the upstream response, and emits `cancelled`. REST and WS each
   expose a cancel adapter; cancellation of unstarted and running jobs has one result.
5. `/api/v1/intel/status` performs the client probe through the service and reports the
   configured model only when Ollama responds and lists it. Frontend model health consumes
   this result, not `settings.json` or the session streaming capability.
6. `docs/api/websocket.md` records the event union and frontend code accumulates `token`
   content by `message_id`; `done` replaces the provisional text with the persisted reply.
   Existing snapshot/entry/status behavior remains for unrelated features.

This trades a small in-memory subscription mechanism for real low-latency delivery and
for avoiding a token-per-row SQLite write pattern.

## Consequences

- Positive: one ordered model stream, real cancellation, accurate status, and one documented
  event model for both browser transports.
- Negative: subscribers receive only events emitted after they attach; reconnects recover the
  durable terminal row from the store rather than replaying tokens.
- Follow-up: network-free stream/cancel/probe fakes must cover NDJSON framing, disconnects,
  and cancellation before and during generation.

## Pattern Impact

- Create proposed PAT-ARCH-015 for the worker-owned stream/event-subscription rule.
- PAT-ARCH-003 is accepted and currently says `generate_tokens` uses a full synchronous
  call off-thread. Replace that sentence only after human sign-off with:
  the worker owns the streaming client call and transports subscribe to its service event
  channel; the shared lock spans the one stream.
- PAT-ARCH-004 is accepted and currently groups “WebSocket generation” with service
  `generate`. Clarify after human sign-off that tools remain one-shot while chat streaming
  uses the same service-owned lock. No rule about tool behavior otherwise changes.
