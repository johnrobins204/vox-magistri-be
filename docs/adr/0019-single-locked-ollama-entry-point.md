---
id: ADR-0019
status: accepted
date: 2026-12-01
requirement: REQ-0038
supersedes: null
superseded_by: null
---

# All Ollama calls use one locked inference-service entry point

## Context

The worker serializes chat requests with `_ollama_lock`, and tools call
`OllamaInferenceService.generate`, which uses the same lock. Query expansion in
`/rules` instead reaches through the service to its raw `OllamaClient` and bypasses
the lock. `generate_tokens` also calls the raw client directly from an async
generator. A REST tool invocation and a worker or WebSocket request can therefore
reach Ollama concurrently.

The expansion helper is declared `async` despite performing synchronous work, and it
logs query and expansion text. It can instead use the inference service's existing
single-prompt interface. The `InferenceService` Protocol does not currently declare
that interface even though tools depend on it.

## Decision

1. `OllamaInferenceService` owns the transport as `_client`. Production code outside
   this service MUST NOT access the raw client.
2. The service provides one private locked helper. The helper acquires `_ollama_lock`,
   performs exactly one client call, and releases the lock on success or failure.
3. Worker chat and public `generate(prompt)` use the private helper.
4. `generate_tokens` remains available and calls `generate` through
   `asyncio.to_thread`, avoiding both lock bypass and event-loop blocking.
5. Query expansion becomes a synchronous function accepting
   `Callable[[str], str]`. `/rules` passes `inference.generate`; its expansion and
   final-answer calls acquire and release the shared lock separately.
6. The `InferenceService` Protocol declares `generate(prompt: str) -> str`.
7. Query-expansion failure is fail-soft. Logs contain counts or exception type names
   only, never prompts, user questions, expanded terms, or exception text.
8. The unused direct-HTTP `get_embedding` helper is removed. Pure
   `cosine_similarity` remains.
9. A mechanical test prevents raw-client, direct `OllamaClient`, or direct model HTTP
   access outside the service.

## Alternatives considered

- **Patch only `/rules`:** smallest immediate edit, but leaves `generate_tokens`
  unlocked and keeps the public transport reachable by future tools.
- **Move locking into `OllamaClient`:** serializes transport calls, but violates the
  service-owned boundary and can be bypassed by tests or alternate transports.
- **Selected: one service-owned locked helper:** one additional helper provides a
  durable invariant with a small, reversible change.

## Consequences

### Positive

- All current model entry points share one lock.
- Tools depend on the public inference-service contract rather than Ollama internals.
- WebSocket generation no longer blocks the event loop on its synchronous transport.
- Future bypasses can be caught mechanically.
- No dependency or public API schema is added.

### Negative

- A keyword miss in `/rules` makes two serialized model calls.
- Tests that monkeypatch the raw client must update from `svc.client` to
  `svc._client`.
- Query expansion remains sequential with the final answer; parallel model use is
  intentionally out of scope.

## Pattern impact

- PAT-ARCH-003: the worker uses the service-owned locked call path rather than the
  transport directly.
- PAT-ARCH-004: tools call only `context["inference"].generate`; raw-client access is
  forbidden.
- PAT-ARCH-009: a lexical miss MAY perform a query-expansion model call before the
  final model call; logs remain counts-only.
