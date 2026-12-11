---
id: ADR-0045
status: proposed
date: 2026-12-11
requirement: REQ-0066
supersedes: null
superseded_by: null
---

# App-owned dependency wiring and acyclic service layers

## Context

[REQ-0066](../requirements/LOG.md) crosses API wiring, schemas, domain services and prompt assembly. Today `app/deps.py` stores one process-wide `_services` value and `app/factory.py` writes it; `app/api/v1/turn.py` calls the turn getter inside the route rather than injecting the workflow; `app/schemas/turn.py` imports `MAX_INPUT_CHARS` from `app.services.messages`; action-economy and attack use local domain-model imports; and prompt construction is split among three intelligence modules with two distinct world-guidance formats. This triggers the ADR rules for a cross-cutting DI convention and multiple viable ownership models. It preserves PAT-ARCH-001, PAT-ARCH-003, PAT-ARCH-020, PAT-ARCH-021 and PAT-ARCH-022 rather than changing their behavioral contracts.

## Decision Drivers

| Dimension | Weight | Why it matters here |
|---|---:|---|
| Simplicity / smallest-edit fit | 25 | `create_app(services=...)`, `build_services`, and current test fixtures already receive a built service dictionary (`app/factory.py`, `app/services/build_services.py`). |
| Reversibility | 15 | Cleanup must not commit the project to a new application framework or construction model. |
| Maintainability for one part-time person | 20 | One explicit owner for services and one import direction reduce hidden coupling across the routes, schemas and services named by REQ-0066. |
| Reuse of existing dependencies and patterns | 10 | FastAPI `Depends`/`Request.app.state`, existing Protocols, and the PAT-ARCH-001 dependency providers suffice; no dependency is needed. |
| Dependency-boundary correctness | 15 | The present module global can leak between app instances, the turn route bypasses injection, and the schema-to-service import is an inverted layer edge. |
| Prompt semantic preservation | 10 | `prompting.py` emits long-form prompts while `world_guide.py` emits compact `WORLD_GUIDANCE` JSON; consolidation must preserve each existing output. |
| Fun / learning value | 3 | Request-scoped FastAPI wiring and cycle cleanup are directly useful without speculative infrastructure. |
| Performance / scalability | 1 | Service lookup is not on a performance-critical path relative to Ollama calls. |
| Security hardening | 1 | No expanded auth, isolation or trust boundary is required. |

## Considered Options

1. **App-state-backed providers:** put the provided service container on `app.state`; make dependency getters request-aware; inject `TurnWorkflowService` through `Depends`; move shared API limits to a neutral schema/config module; use top-level safe domain imports; centralize prompt builders while retaining thin semantic adapters.
2. **Lifespan-owned typed container:** move service construction, startup and shutdown into a new lifespan context that installs a typed dataclass on `app.state`; inject that container everywhere.
3. **Status quo:** retain `deps._services`, direct turn lookup, schema-to-service and local model imports, plus the three prompt construction homes.

## Rubric Scoring

Scores are 1–5 (5 best); totals are normalized to 100.

| Option | Simplicity 25 | Reversibility 15 | Maintainability 20 | Reuse 10 | Boundaries 15 | Prompt semantics 10 | Fun 3 | Performance 1 | Security 1 | Weighted Total |
|---|---|---|---|---|---|---|---|---|---|---:|
| 1. App-state-backed providers | 5: reuses the current build/fixture boundary (`factory.py`, `build_services.py`) | 5: no construction or public API redesign | 5: one app-local owner and normal Depends path | 5: FastAPI and existing Protocols only | 5: removes the global and inverted/local edges explicitly named in REQ-0066 | 5: adapters can keep both current text formats byte-for-byte | 3: focused cleanup with little framework ceremony | 3: negligible lookup cost | 3: sane existing behavior unchanged | **98** |
| 2. Lifespan-owned container | 2: requires moving construction/shutdown and adapting fixtures | 4: typed ownership is clear, but larger migration | 5: strongest lifecycle ownership | 3: adds a new container/lifecycle abstraction for one app | 5: gives all collaborators one typed owner | 5: prompt cleanup is independent | 4: lifecycle work has learning value | 3: negligible | 3: unchanged | **73** |
| 3. Status quo | 1: leaves every reported seam to be revisited | 1: global ownership complicates multiple app instances | 1: hidden lookup and import direction remain (`deps.py`, `turn.py`, `schemas/turn.py`) | 5: uses existing code unchanged | 1: violates REQ-0066's MUST clauses | 5: preserves behavior by making no change | 1: no cleanup learning | 4: no additional lookup | 3: unchanged | **37** |

## Decision Outcome

Choose **Option 1: app-state-backed providers**. It wins because FastAPI already provides request access to an app-local state object and the project already constructs services before `create_app`, so the required correction needs no lifecycle rewrite. The trade-off is that service construction remains external to FastAPI rather than becoming lifespan-owned; this is deliberately the smaller and more reversible boundary for this project.

Detailed direction:

| Surface | Decision |
|---|---|
| `app/factory.py` / `app/deps.py` | Store the provided service registry on `app.state`; dependency getters read from `Request` and retain the existing named provider API. |
| `app/api/v1/turn.py` | Inject the turn workflow parameter with `Depends`, and use the injected draft/workflow dependency rather than fetching services inside the handler. |
| Schemas | Move shared request-size constants to a layer with no service imports; `app.schemas.*` remains data-only and does not import `app.services.*`. |
| Domain imports | Import `Character`, `EncounterState` and action-economy contracts at module scope where their actual dependency graph permits it; do not hide cycles with function-local imports or service locators. |
| Prompt construction | Make `prompt_builders.py` the canonical pure implementation home. `prompting.py` and `WorldGuide` remain thin public adapters only where needed, preserving each current output format and PAT-ARCH-003 purity. |

## Consequences

- Positive: app instances no longer share a module-global registry; route dependencies become testable through FastAPI; import layering is explicit; prompt semantics remain unchanged.
- Negative: every dependency getter signature gains request context, and prompt builder call sites move during cleanup.
- Follow-up work or risks accepted: characterization checks must pin prompt strings before movement; lifespan migration remains separate REQ-0067 scope.

## Pattern Impact

Uses PAT-ARCH-001 and PAT-ARCH-003 without changing their accepted semantics. Adds proposed PAT-ARCH-025 for app-owned dependency providers and acyclic layer direction; no accepted pattern is changed.
