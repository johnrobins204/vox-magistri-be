---
id: PAT-ARCH-029
category: architecture
status: accepted
supersedes: null
superseded_by: null
---

# Registered ephemeral inference workflows

## Problem

Independent callers can multiply model providers, bypass serialization, make
partial state durable, and apply inconsistent retry, trace and queue behavior.

## Context

Use for backend work that needs one or more LLM generations. The transport is
the existing service-owned Ollama boundary (PAT-ARCH-004 and PAT-ARCH-015).
Do not use this pattern for deterministic non-LLM state transitions, and do not
expose it as a general user-authored workflow language.

## Solution

1. One fixed `OllamaInferenceService` owns one private Ollama client configured
   for `llama3.1:8b`; production callers submit work only to that service.
2. Composition is a list of registered, coded Python steps with typed
   Pydantic inputs and outputs. Unknown names, dynamic imports and client-
   supplied implementations are rejected. A declaration allows 1-3 sequential
   LLM generations (default 1); an LLM step allows 0-3 retries (default 0).
3. Every step emits the same trace shape (workflow, step, generation, attempt,
   state and timing/error metadata). Trace and token events are publishable for
   debugging but prompts and authoritative intermediate content are never
   retained as resume input.
4. One FIFO worker executes at most one item; the waiting queue holds at most
   three. State remains in memory in that job until its final atomic commit.
   There is no durable checkpoint, resume operation or partial write.
5. Add an architectural test guard for provider ownership, fixed model, closed
   registration, workflow bounds, queue capacity and absence of resume or
   workflow-state persistence APIs. Migrate call-response first, complex
   workflows second and rules lookup last.

## Consequences

- One inspectable execution and debugging model with bounded work.
- Workflow migration must create explicit typed step adapters.
- Reconnects and restarts recover only committed state; partial work is lost.
- The three-item cap rejects excess submissions earlier than the old queue.

## Examples

Introduced by ADR-0057 / REQ-0084. Current anchors are
`app/services/inference_service.py` and `app/intelligence/client.py`; callers
will be migrated after PAT-ARCH-029 is accepted.
