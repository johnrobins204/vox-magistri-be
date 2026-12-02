---
id: PAT-ARCH-015
category: architecture
status: accepted
supersedes: null
superseded_by: null
---

# One worker-owned, cancellable Ollama stream for every transport

## Problem

Independent REST and WebSocket inference paths can overlap model calls, create different
prompt pipelines, serialize different terminal events, or cancel only queued work.

## Context

Use for session inference that exposes partial assistant output. It builds on
PAT-ARCH-001 (transports are adapters), PAT-ARCH-003 (worker-built prompts), PAT-ARCH-005
(documented API/WS contracts), and ADR-0019 (service-owned locked model access).

## Solution

1. `OllamaClient` owns Ollama wire details, including NDJSON streaming and a real tags
   probe. Production code calls it only through `OllamaInferenceService`.
2. The FIFO worker is the one stream producer. It holds the shared model lock for one
   stream, checks a thread-safe cancellation signal between chunks, persists the final
   reply, and marks the user message terminal.
3. The service publishes ordered per-message `token`, `done`, `error`, and `cancelled`
   events through one thread-safe channel. REST SSE and WebSocket are subscribers and do
   not call Ollama or accumulate the authoritative reply themselves.
4. Cancellation from either transport enters `OllamaInferenceService.cancel`. A running
   stream closes on the next chunk and reaches the same cancelled terminal state as an
   unstarted queued job.
5. Health endpoints call a service probe; neither configuration presence nor the
   `streaming` session capability is evidence that Ollama or the configured model is
   available.
6. Frontends identify stream events by the server message id and treat `done` as the
   transition to the persisted reply. The WS event union is documented in
   `docs/api/websocket.md`.

## Consequences

- One prompt, queue, model lock, event sequence, and reply writer across transports.
- Event replay after reconnect is intentionally absent; the store remains the recovery
  source.
- Streaming tests use an in-process fake NDJSON client and require no Ollama process.

## Examples

See ADR-0024 and `REQ-0007`. Implementation examples do not exist until the requirement is
implemented.
