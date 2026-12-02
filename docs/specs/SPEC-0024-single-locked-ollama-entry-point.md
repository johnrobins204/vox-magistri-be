---
id: SPEC-0024
requirement: REQ-0038
adr: ADR-0019
status: accepted
date: 2026-12-01
---

# Route Ollama calls through one locked inference-service entry point

## 1. Requirement

REQ-0038 and ADR-0019.

- Every Ollama request MUST enter through `OllamaInferenceService`.
- Tools MUST NOT access the raw Ollama client.
- Worker chat, single generation, and WebSocket generation MUST share one lock.
- Query expansion MUST remain fail-soft and synchronous.
- Prompt and user text MUST NOT appear in logs.

## 2. Test Spec

Run focused tests while iterating and `scripts/gate.sh` after all work packages.

### WP-1 tests

- Verify the worker chat path and `generate` observe the shared lock as held.
- Verify concurrent service calls never have more than one active client call.
- Verify an exception releases the lock.
- Verify `generate_tokens` calls no client method while holding the event-loop thread,
  delegates through the locked service path, and releases the lock.
- Location: `tests/test_slash_dispatch.py` and the existing WebSocket tests.

### WP-2 tests

- An unmatched `/rules` query expands through an inference object exposing only
  `generate`; no `client` attribute is required.
- Expansion and final-answer prompts are delivered in order through `generate`.
- Expansion failure is returned as an empty list without leaking the model error.
- A successful expansion reruns selection with the expanded terms.
- Locations: `tests/test_rules_tool.py` and `tests/test_query_expansion.py`.

### WP-3 tests

- The `InferenceService` Protocol includes the public generation operation.
- Existing service and tool stubs remain compatible.
- Tool-context documentation and mechanically checked imports enforce the boundary.
- Locations: `tests/test_type_defs.py` and `tests/test_patterns.py`.

### WP-4 tests

- `cosine_similarity` behavior remains unchanged.
- No direct embedding HTTP helper remains.
- Location: existing embedding-related tests, or `tests/test_embeddings.py`.

### WP-5 tests

- Source scanning proves `.client`, `OllamaClient`, and model HTTP calls appear only
  in the inference service or explicitly allowed client infrastructure.
- Sentinels representing user questions, prompts, and expanded terms do not appear
  in captured logs.
- Concurrent worker, generate, and WebSocket requests do not overlap.
- Locations: `tests/test_patterns.py`, `tests/test_slash_dispatch.py`, and targeted
  rule/query-expansion tests.

## 3. Work Packages

### WP-1: Centralize the locked service call path

- **Files:** `app/services/inference_service.py`, targeted existing tests.
- **Inputs:** Current `_ollama_lock`, worker, generation, and WebSocket paths.
- **Outputs:** Private `_client`, private locked helper, and locked/threaded service
  calls for all three entry paths.
- **Acceptance criteria:** WP-1 tests pass; no store operation is performed under the
  lock; an exception cannot leave the lock acquired; worker and WebSocket behavior
  remains observable and unchanged apart from serialization.
- **Patterns:** PAT-ARCH-003, PAT-ARCH-004.

### WP-2: Route rules query expansion through the service

- **Files:** `app/intelligence/query_expansion.py`,
  `app/intelligence/tools/rules.py`, `tests/test_rules_tool.py`,
  `tests/test_query_expansion.py`.
- **Inputs:** Public service `generate` and existing deterministic rule selector.
- **Outputs:** Synchronous expansion accepting a callable; no `asyncio.run` or raw
  client access; counts-only/error-type-only logging.
- **Acceptance criteria:** WP-2 tests pass; a two-call unmatched query succeeds; an
  expansion error still permits the final answer; no sensitive text is logged.
- **Patterns:** PAT-ARCH-004, PAT-ARCH-009.

### WP-3: Formalize the inference boundary

- **Files:** `app/type_defs.py`, `app/services/tool_service.py`, targeted type and
  pattern tests.
- **Inputs:** Existing `InferenceService` Protocol and tool context construction.
- **Outputs:** Protocol declaration for `generate`; tool-context documentation that
  exposes only the service boundary.
- **Acceptance criteria:** WP-3 tests pass and production tools require no transport
  or private service members.
- **Patterns:** PAT-ARCH-004.

### WP-4: Remove direct embedding HTTP access

- **Files:** `app/intelligence/embeddings.py`, embedding tests.
- **Inputs:** `get_embedding` has no callers; `cosine_similarity` remains used.
- **Outputs:** Removal of `get_embedding` and its direct URL/HTTP implementation.
- **Acceptance criteria:** WP-4 tests pass; direct model HTTP access no longer exists
  outside the Ollama client; cosine behavior remains unchanged.
- **Patterns:** PAT-ARCH-003, PAT-ARCH-004.

### WP-5: Enforce the architectural invariant

- **Files:** `tests/test_patterns.py` and focused concurrency/privacy tests.
- **Inputs:** WP-1 through WP-4.
- **Outputs:** Mechanical regression checks for raw-client access, direct transport
  use, concurrency, lock release, and log privacy.
- **Acceptance criteria:** All WP-5 tests pass and a future raw-client bypass outside
  the allowlist fails with a concise message.
- **Patterns:** PAT-ARCH-003, PAT-ARCH-004, PAT-ARCH-009.

### WP-6: Record and verify the decision

- **Files:** ADR-0019, SPEC-0024, `docs/patterns/INDEX.md`, backlog metadata.
- **Inputs:** Completed WP-1 through WP-5 and human-approved pattern amendment.
- **Outputs:** Linked requirement/ADR/spec, mechanically enforced pattern row, final
  task status, and passing repository gate.
- **Acceptance criteria:** document budgets pass, `scripts/spec_slice.py SPEC-0024
  --list` succeeds, and `scripts/gate.sh` is green.
- **Patterns:** PAT-ARCH-003, PAT-ARCH-004, PAT-ARCH-009.

## 4. Other Details

- **Risks:** A non-reentrant lock must never wrap `generate` from an already locked
  code path.
- **Rollback:** Keep the public tool and transport contracts unchanged so the service
  internals can be reverted independently.
- **Patterns:** ADR-0019 accepted; PAT-ARCH-003/004/009 amended by this work.
- **Non-goals:** Streaming tokens, alternate model providers, embeddings-based
  retrieval, and production concurrency scaling.
