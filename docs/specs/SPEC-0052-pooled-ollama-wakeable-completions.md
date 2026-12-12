---
id: SPEC-0052
requirement: REQ-0065
adr: ADR-0044
status: implemented
date: 2026-12-11
---

# Pooled Ollama I/O and wakeable completion paths

## 1. Requirement

[REQ-0065](../requirements/LOG.md#req-0065). Accepted architecture:
[ADR-0044](../adr/0044-pooled-ollama-and-wakeable-completions.md).

- Keep the FIFO worker, synchronous inference callers and PAT-ARCH-015 event
  contract; change internal I/O and wakeup mechanics only.
- One `OllamaClient` owns a reusable `httpx.AsyncClient`; its private async
  lifecycle has one explicit close path.
- REST SSE and WebSocket completion waiters use a wakeable `Queue`- or
  `Event`-based subscription primitive, not sleep polling.
- Session-opening synchronization must remain race-safe while retaining no
  completed session lock; completed WebSocket reply tasks must leave the set.
- Existing one-shot, streaming, cancellation, durable terminal, timeout and
  error behavior must remain observable.

## 2. Test Spec

Tests must run without an Ollama process. Each package starts by adding or
updating its tests and observing the pre-fix failure, then implements the smallest
change. Structural checks are limited to the named synchronization surfaces.
Focused pytest runs cover behavior; `scripts/gate.sh` covers the final gate.

### WP-1

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-1.1 | Repeated `chat`, `embed`, `chat_stream` and health probe calls on one client | Every operation is issued through the same pooled `httpx.AsyncClient`; no module-level request and no per-operation client is constructed | `tests/test_ollama_client.py`, `tests/test_ollama_embeddings.py`, `tests/test_ollama_streaming.py` |
| T-1.2 | Stream cancellation, iterator close, and stream failure | The async response/iterator closes at the safe boundary and existing `IntelligenceError` mapping and output ordering remain intact | `tests/test_ollama_streaming.py` |
| T-1.3 | Client close and inference-service shutdown | Client close is idempotent, stops its private I/O lifecycle, closes the pool, and is invoked by service shutdown without reopening it for later calls | `tests/test_ollama_client.py`, `tests/test_inference_streaming.py` |
| T-1.4 | Transport ownership regression | Raw httpx calls in production remain confined to `OllamaClient` and use its one `AsyncClient`; existing service-only model-access guards still pass | `tests/test_patterns.py` |

### WP-2

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-2.1 | Await a subscription before and during event publication | The waiter blocks without polling and resumes with events in publication order, including one terminal event | `tests/test_inference_streaming.py` |
| T-2.2 | Late subscriber and unsubscribe | Existing pending/terminal delivery is preserved; removing the subscriber releases its wakeup registration | `tests/test_inference_streaming.py` |
| T-2.3 | Running SSE stream receives token then terminal events | `stream_message` completes on the subscription wakeup, preserves framing and terminality, and never calls `asyncio.sleep` | `tests/test_rest_streaming.py` |
| T-2.4 | SSE disconnect or client wait cancellation | Local subscription cleanup runs exactly once and the worker continues independently | `tests/test_rest_streaming.py` |

### WP-3

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-3.1 | WebSocket waits for a service event while no event exists | `_await_reply` suspends on the wakeable subscription rather than polling the store or sleeping; token/entry/done/error/cancelled output remains ordered | `tests/test_ws_session.py` |
| T-3.2 | Timeout before terminal completion | A bounded wait expires through the async timeout mechanism, sends the current timeout error, and unsubscribes | `tests/test_ws_session.py` |
| T-3.3 | Reply task completes normally or with failure | The task's done callback removes it from the active set promptly, without retaining completed tasks until disconnect | `tests/test_ws_session.py` |
| T-3.4 | WebSocket reply-wait surface | `_await_reply` contains no `asyncio.sleep`; task creation sites install cleanup callbacks before the task can remain in `reply_tasks` | `tests/test_ws_session.py` |

### WP-4

| ID | Exercise | Expected observable outcome | Target |
|---|---|---|---|
| T-4.1 | Repeated successful and failed openings for many distinct session ids | `_opening_locks` retains no lock after the last waiter for an id exits, whether the operation succeeds or raises | `tests/test_turn_api.py` |
| T-4.2 | Concurrent opens for one session and concurrent opens for distinct sessions | Same-id calls still serialize and create one opening; distinct ids are not serialized, and each lock entry is removed after use | `tests/test_turn_api.py` |
| T-4.3 | Opening-lock ownership regression | The only named lock map is bounded by race-aware acquisition/release cleanup, while route idempotency and 404/502 behavior remain unchanged | `tests/test_turn_api.py` |

## 3. Work Packages

### WP-1: Put all Ollama I/O behind one pooled async client lifecycle
- **Code-writer:** Python Developer
- **Files:** `app/intelligence/client.py`,
  `app/services/inference_service.py`, `tests/test_ollama_client.py`,
  `tests/test_ollama_embeddings.py`, `tests/test_ollama_streaming.py`,
  `tests/test_inference_streaming.py`, `tests/test_patterns.py`.
- **Inputs:** `httpx` supplies `AsyncClient`; current `OllamaClient` sync APIs,
  streaming NDJSON contract, probe semantics, cancellation iterator-close use,
  and `OllamaInferenceService.shutdown` are the compatibility boundary.
- **Outputs:** One long-lived pooled `AsyncClient` owned by `OllamaClient`, a
  private event-loop bridge for the existing sync `chat`, `generate`, `embed`,
  `probe_health`, and `chat_stream` façades, plus an idempotent close operation
  invoked by inference-service shutdown.
- **Acceptance criteria:** Add T-1.1–T-1.4 first and make them pass. All Ollama
  traffic reuses the single pool; `chat_stream` remains a closeable synchronous
  iterator and cancellation still closes the active response. The bridge orders
  yields and propagates/memoizes terminal exceptions as the current contract
  requires, without blocking the process event loop. Service shutdown stops
  worker use, closes the pool, and is safe to call more than once. No direct
  model/HTTP entry point is added outside this client/service boundary, and
  configured timeouts plus existing error text behavior remain intact.
- **Patterns used/created:** PAT-ARCH-015, PAT-ARCH-003, PAT-ARCH-004,
  PAT-SPEC-001; PAT-CODE-001 conventions apply. None created.

### WP-2: Expose wakeable inference events and use them for REST SSE
- **Code-writer:** Python Developer
- **Files:** `app/services/inference_service.py`, `app/api/v1/session.py`,
  `tests/test_inference_streaming.py`, `tests/test_rest_streaming.py`.
- **Inputs:** The service worker publishes ordered per-message events into
  `InferenceSubscription`; pending-token and bounded terminal replay behavior
  already exist. Public route framing, durable late-terminal reads, subscriber
  cleanup, cancellation and store recovery must remain compatible.
- **Outputs:** An awaitable wakeable subscription method backed by a `Queue` or
  `Event` primitive across the worker/application thread boundary, with
  unchanged synchronous drain compatibility if existing in-repo callers
  require it. `stream_message` waits on that method and no longer sleep-polls.
- **Acceptance criteria:** Add T-2.1–T-2.4 first and make them pass. Publication
  must wake an already-waiting async consumer without a periodic timer; tokens,
  terminal event and late-subscription replay remain ordered and bounded.
  `stream_message` MUST emit the existing SSE frames, return after exactly one
  terminal event, use the store only for the already-terminal fast path, and
  unsubscribe on completion, disconnect or cancellation. A disconnected SSE
  consumer MUST NOT cancel or publish a second inference terminal event.
- **Patterns used/created:** PAT-ARCH-015, PAT-ARCH-001, PAT-ARCH-005,
  PAT-SPEC-001; none created.

### WP-3: Make WebSocket reply waits and task retention wakeable and self-cleaning
- **Code-writer:** Python Developer
- **Files:** `app/api/v1/ws.py`, `tests/test_ws_session.py`.
- **Inputs:** WebSocket actions, `_await_reply` event ordering, timeout policy,
  durable terminal store fallback and reply task set exist. The subscription
  exposes an awaitable method that wakes on service event publication and
  preserves event order.
- **Outputs:** `_await_reply` waits on events through that subscription, uses an
  async bounded timeout, and every task added to `reply_tasks` receives a done
  callback that discards it. Disconnect cleanup still cancels only tasks that
  remain active.
- **Acceptance criteria:** Add T-3.1–T-3.4 first and make them pass. The reply
  waiter MUST NOT call `asyncio.sleep` or repeatedly read the store to detect
  normal event completion. It MUST preserve user entry, tokens, persisted
  assistant entry, one terminal event, timeout error and late-terminal behavior.
  Completion, exception or cancellation removes the task from the active set
  without waiting for socket disconnect; callback and explicit disconnect
  cleanup MUST be race-safe. Subscriber release runs in `finally`, and client
  disconnect MUST NOT cancel the worker-owned job.
- **Patterns used/created:** PAT-ARCH-015, PAT-ARCH-001, PAT-ARCH-005,
  PAT-SPEC-001; none created.

### WP-4: Bound session-opening lock retention
- **Code-writer:** Python Developer
- **Files:** `app/api/v1/turn.py`, `tests/test_turn_api.py`.
- **Inputs:** Opening narration is idempotent after store persistence;
  `_opening_locks` serializes concurrent calls for one session. Existing
  successful, failed, 404 and 502 route responses are the behavior baseline.
- **Outputs:** A small lock acquisition/release helper that shares one lock among
  overlapping waiters for a session id and removes the lock only after the last
  user and waiter release it; a focused test inventory for the named map.
- **Acceptance criteria:** Add T-4.1–T-4.3 first and make them pass. After every
  opening attempt finishes, successful or exceptional, the session has no
  retained lock entry. Overlapping calls for the same id observe the same lock
  and cannot each create an opening; acquisition and removal are race-aware so
  one finisher cannot delete a lock still in use by another caller. Distinct
  session ids proceed independently. Existing opening idempotency, persisted
  narrative count, error mapping and route status codes remain unchanged.
- **Patterns used/created:** PAT-SPEC-001, PAT-ARCH-001; none created.

## 4. Other Details (at most ten lines)
- **Risks:** Cross-thread async handoff can deadlock, lose a wakeup or double-close; tests must cover blocked publication and idempotent teardown.
- **Rollback plan:** Revert one work package at a time; retain PAT-ARCH-015's worker ownership and durable terminal reads.
- **Patterns applied/created:** accepted PAT-ARCH-015, PAT-ARCH-001/003/004/005, PAT-SPEC-001 and PAT-CODE-001 apply; none created or changed.
- **Non-goals:** No native-async worker migration, provider change, public API redesign, distributed scale work, lock LRU/cap policy, or retry/model-health semantic changes.
