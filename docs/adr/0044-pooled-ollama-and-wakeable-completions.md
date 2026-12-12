---
id: ADR-0044
status: accepted
date: 2026-12-11
requirement: REQ-0065
supersedes: null
superseded_by: null
---

# Pooled Ollama I/O and wakeable completion paths

## Context

REQ-0065 closes implementation gaps in the accepted streaming design: `OllamaClient`
creates module-level `httpx` requests and a new synchronous client per stream
(`app/intelligence/client.py`); SSE and WebSocket subscribers sleep while draining a
thread queue (`app/api/v1/session.py:225`, `app/api/v1/ws.py:153`); `_opening_locks`
grows without removal (`app/api/v1/turn.py:31`); and WebSocket reply tasks are retained
until disconnect (`app/api/v1/ws.py:245`). PAT-ARCH-015 already owns the producer and
event-contract architecture, so this decision selects the smallest compatible lifecycle
and synchronization mechanics rather than changing that pattern.

**ADR triggers:** more than one viable implementation can satisfy the MUSTs, and the
choice affects the client and worker lifecycle across shutdown, tools, REST, and WS.

## Decision Drivers

| Dimension | Weight | Why |
|---|---:|---|
| Simplicity / smallest edit | 3 | Keep the current FIFO worker and API contracts. |
| Reversibility | 3 | The internal I/O bridge should not force public call-site churn. |
| One-person maintainability | 3 | One event and cleanup model is cheaper to diagnose. |
| Existing patterns/dependencies | 2 | httpx and PAT-ARCH-015 already supply the intended boundary. |
| Fun / learning | 2 | Focused async/thread bridging is useful without replacing the architecture. |
| Performance / scalability | 1 | Pool reuse and wakeups matter locally; scale is out of scope. |
| Security hardening | 1 | No additional hardening is requested. |
| Requirement correctness | 3 | Pooling, no sleep polling, bounded state, and task cleanup are all mandatory. |
| Completion/lifecycle hygiene | 2 | Streams, locks, tasks, and the pooled client must have explicit ends. |

## Considered Options

1. Retain the FIFO worker and give `OllamaClient` one long-lived `AsyncClient` driven by
   a private I/O loop, with synchronous façades for existing worker/tool callers.
2. Convert the inference worker and all inference/tool call paths to a native async
   pipeline, then expose narrow synchronous bridges at remaining legacy boundaries.
3. Add wakeable notifications and bounded cleanup, but continue creating an HTTP client
   for individual operations.
4. Status quo.

## Rubric Scoring

Scores are 1–5; weighted total is `sum(score × weight)`, maximum 100.

| Option | Simp | Rev | Maint | Reuse | Fun | Perf | Sec | Correct | Hygiene | Total |
|---|---|---|---|---|---|---|---|---|---|---:|
| 1. Pooled client behind a private I/O loop | 4: only client internals and subscriber primitives change | 5: current sync service/tool API remains intact | 4: one bridge owns loop, pool, and close | 5: reuses httpx and PAT-ARCH-015 worker ownership | 3: bounded async/thread bridge is focused | 4: connections are pooled and adapters sleep-free | 3: lifecycle unchanged except pooled-client cleanup | 5: directly covers all four MUST areas | 5: shutdown closes pool; terminal wakeups release consumers | **87** |
| 2. Convert the worker pipeline to native async | 2: worker, tools, store calls, and protocols cross an async boundary | 3: later sync callers require bridges or migration | 3: clearer I/O but broader split to maintain | 3: keeps httpx yet changes established worker/tool calls | 5: substantial async orchestration | 4: no event-loop polling and pooled transport | 3: same sane timeout boundaries | 5: can satisfy all MUSTs | 4: task and client ownership is explicit, but more cancellation edges | **70** |
| 3. Wakeable adapters with per-operation HTTP clients | 4: avoids the client-bridge work | 3: polling fixes remain useful but HTTP creation can later change | 3: two synchronization systems but one worker remains | 4: uses asyncio primitives and existing client methods | 2: mostly incremental plumbing | 2: repeats connection setup instead of pooling | 3: unchanged trust boundary | 1: fails the pooled-client MUST; disqualified | 3: tasks/locks improve while client lifecycle remains transient | **56** |
| 4. Status quo | 5: no edit | 5: no new internal contract | 2: three cleanup/polling defects remain duplicated | 5: current files and dependencies only | 1: preserves known defects | 3: existing local stream works but wastes polling/setup | 3: unchanged | 1: fails every stated MUST; disqualified | 1: unbounded locks/tasks and no pooled close | **59** |

## Decision Outcome

Choose **Option 1 (87/100)**.

`OllamaClient` will own one `httpx.AsyncClient` whose lifecycle and async operations run
on a private event loop, while its current synchronous façade feeds the one FIFO worker
and synchronous tool calls. Its stream bridge will be cancellable and closed during
service shutdown. Inference subscriptions will expose a wakeable Queue-or-Event based
completion path so REST SSE and WebSocket wait without sleep polling; WebSocket task
done callbacks will discard completed tasks. Opening locks will use bounded,
race-aware reference/count cleanup rather than an immortal session-keyed map.

This trades a small client/thread bridge for avoiding a repository-wide async migration.

## Consequences

- Positive: pooled Ollama connections, wake-driven transports, and explicit cleanup
  while PAT-ARCH-015 and existing sync service contracts remain intact.
- Negative: the client adapter must carefully bridge cancellation, exceptions, and
  shutdown across its private loop and the worker thread.
- Follow-up: tests should detect client reuse/close, absence of adapter sleep polling,
  bounded opening-lock retention, terminal wakeups, and callback task removal.

## Pattern Impact

- Apply accepted PAT-ARCH-015; no semantic change, supersession, or accepted-pattern
  mutation is needed.
- Create no new pattern.
