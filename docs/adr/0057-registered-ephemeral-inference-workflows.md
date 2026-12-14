---
id: ADR-0057
status: accepted
date: 2026-12-13
requirement: REQ-0084
supersedes: null
superseded_by: null
---

# Registered ephemeral inference workflows

## Context

The supplied REQ-0084 direction needs one fixed Ollama provider and a bounded,
traceable workflow layer. Today `OllamaInferenceService` already owns the raw
client and serialized model calls (`app/services/inference_service.py`), but
`MAX_QUEUE_SIZE` is 20, the configured model is `llama3.1:8b`
(`settings.json` and `app/config.py`), and multi-call behavior is distributed
among tools and adjudication services. `SPEC-0075` presently describes an
unrelated agent-interview change and must not drive implementation of this ADR.

**Triggers:** the boundary is cross-cutting, has multiple viable designs, and
is costly to reverse once every inference caller adopts it.

## Decision Drivers

| Dimension                                | Weight | Why it matters                                                                                   |
| ---------------------------------------- | -----: | ------------------------------------------------------------------------------------------------ |
| Simplicity / smallest-edit fit           |     18 | The existing worker, lock and streaming channel should be extended, not replaced.                |
| Reversibility                            |     10 | Workflow declarations must remain ordinary Python with no data-contract lock-in.                 |
| Maintainability for one part-time person |     18 | One registry, one executor and one trace shape reduce debugging surfaces.                        |
| Reuse of patterns/dependencies           |     12 | PAT-ARCH-004/015 already establish service-owned transport, FIFO and streaming; Pydantic exists. |
| Requirement / lifecycle correctness      |     24 | Atomic commit, no resume, bounded generations/retries, and fixed queue capacity are mandatory.   |
| Mechanical enforceability                |     12 | The boundary, registry and limits must be testable without Ollama.                               |
| Fun / learning                           |      3 | Typed local composition is useful without framework work.                                        |
| Performance / scalability                |      1 | One local worker is explicitly sufficient.                                                       |
| Security hardening                       |      2 | Closed step types and provider ownership are sane local boundaries.                              |

## Considered Options

1. **Typed registered Python composition behind the existing service.** Coded
   step classes register under closed names; a single compositor executes
   sequential steps, produces one common trace and buffers ephemeral state
   until one atomic commit.
2. **External declarative DSL/interpreter.** Store workflows as YAML/JSON and
   interpret step names, retry and generation controls at runtime.
3. **Status quo: per-caller orchestration through `generate`.** Keep each tool,
   narration and rules path responsible for sequencing, retries and traces.

## Rubric Scoring

Scores 1-5; totals are normalized to 100.

| Option                       |                                            Simp 18 |                                                                       Rev 10 |                                                                                   Maint 18 |                                          Reuse 12 |                                                            Correct 24 |                                                               Enforce 12 |                             Fun 3 |                                           Perf 1 |                                                   Sec 2 |  Total |
| ---------------------------- | -------------------------------------------------: | ---------------------------------------------------------------------------: | -----------------------------------------------------------------------------------------: | ------------------------------------------------: | --------------------------------------------------------------------: | -----------------------------------------------------------------------: | --------------------------------: | -----------------------------------------------: | ------------------------------------------------------: | -----: |
| 1. Typed registry/compositor | 4: extends the worker rather than adding a runtime |                           5: Python steps and typed contracts evolve locally |                                                  5: one executor, trace and failure policy | 5: uses service, Pydantic, Queue and PAT-ARCH-015 |               5: can validate every bound and hold state until commit |    5: AST/import checks and closed registry tests can prove the boundary |        4: focused workflow design | 4: sequential local execution matches one worker |                        4: only registered types can run | **94** |
| 2. DSL/interpreter           |     2: adds parser, schema, loader and interpreter | 4: data workflows change without deployment but need compatibility decisions |                     3: one executor, but runtime validation and DSL debugging are new work |          2: no existing DSL stack in requirements | 5: can express all bounds, though external references need validation |                3: schema checks help but execution authority is indirect | 5: language design is educational |     3: parsing cost is negligible but irrelevant | 2: a generic interpreter broadens the reachable surface | **69** |
| 3. Status quo                |                                         5: no edit |                                                    5: nothing new to migrate | 1: sequencing and failure policy already differ across `rules`, `narrate` and adjudication |                       4: existing service remains |   1: queue is 20, model differs, retries/traces/state are not uniform | 1: model access is guarded, but workflow invariants have no common owner |            1: no focused learning |                         5: already works locally |                   3: current raw-client guard is strong | **58** |

## Decision Outcome

Choose **Option 1 (94/100)**. Introduce a typed workflow registry and one
sequential executor behind `OllamaInferenceService`; callers submit one
workflow request rather than orchestrating provider calls. Every executable step
is coded Python, registered by a unique name, and typed at input/output
boundaries. A workflow declaration may name only registry entries and permits
1-3 LLM generations (default 1). Each LLM step permits 0-3 retries (default 0);
all steps append to one trace contract.

The one FIFO worker remains the sole active executor. Its `Queue` capacity
becomes 3, so there is at most one active item and three waiting. Workflow
state is process-local and held only in the active job; it cannot be read or
resumed. The final coded commit step performs one atomic store operation, while
errors and retries leave no intermediate durable state. Debug subscriptions
receive trace/stream events; debug and operations log retention is bounded to
seven days or 1 GB, whichever is first.

The provider is a single Ollama adapter fixed to `llama3.1:8b`; production code
cannot instantiate another provider or choose another model. `OllamaClient`
remains private to the inference service. Call-response workflows migrate
first, complex adjudication/narration workflows second, and `/rules` last.
Mechanical guards cover one private transport owner, closed typed-step
registration, bounded declarations, three-item queue capacity, and no
workflow-state persistence/resume API.

The trade-off is a small orchestration layer and caller migration rather than
retaining free-form per-tool generation or introducing a generic DSL.

## Consequences

- Positive: one fixed provider boundary, bounded scheduling, consistent retry
  and trace semantics, and atomic workflow outcomes.
- Negative: existing multi-call paths require explicit step registration and
  migration; the 3-item queue rejects more work than today's 20-item queue.
- Risks accepted: debug events are not a replay or resume mechanism, and logs
  may expire before seven days when 1 GB is reached.
- Follow-up: repair the REQ/spec identifier mismatch before implementation;
  add the structural tests in the first spec package, then migrate in the
  required order. `PAT-ARCH-015` remains accepted because this decision extends
  its worker-owned boundary without replacing it.

## Pattern Impact

- Create proposed PAT-ARCH-029 for typed registered, ephemeral inference
  workflow composition.
- Apply accepted PAT-ARCH-004 and PAT-ARCH-015; no accepted-pattern semantic
  change or status change is made.
